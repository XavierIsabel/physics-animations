"""Automated composition checks for 2-D scenes.

Rendering a scene is not the same as verifying it. Most of the layout bugs in
this repo were invisible in the source and only showed up on one held frame
somewhere in the middle of a scene: a caption clipped at the frame edge, two
captions overlapping, a label struck through by an axis, sibling captions that
ended at different sizes. Each cost a debugging cycle to find by eye.

This module finds them mechanically. `Compose.audit()` inspects everything
currently on screen and reports overlaps, frame overruns and size drift.

It runs on `self.wait()` -- deliberately. A hold is exactly the moment the
viewer stops and reads, so the compositions worth checking are the ones being
held. Auditing is off unless MANIM_AUDIT is set, so ordinary renders are
untouched:

    MANIM_AUDIT=1 uv run manim render projects/02_polarization/s4_energy.py S4Energy -ql

Only 2-D scenes are audited. In a ThreeDScene the world coordinates of a
3-D mobject and the screen coordinates of a fixed-in-frame label are not
comparable, so bounding-box overlap there would be noise; verify those by
sampling frames instead (see the skill's verify reference).
"""

from __future__ import annotations

import os
import sys

from manim import config

# Manim's default frame. Anything reaching past this is clipped on screen.
FRAME_W = config.frame_width
FRAME_H = config.frame_height
EDGE_MARGIN = 0.10        # how close to the edge counts as "clipped"
OVERLAP_AREA = 0.12       # ignore slivers: bounding boxes are generous
TEXTISH = ("Text", "MarkupText", "MathTex", "Tex", "SingleStringMathTex",
           "DecimalNumber", "Integer")


def _is_textish(mob) -> bool:
    return any(k.__name__ in TEXTISH for k in type(mob).__mro__)


def _box(mob):
    """(left, right, bottom, top) in screen units, or None if it has no extent.

    Uses the critical-point accessors, NOT `get_center()` with `.width`: for a
    NumberPlane those disagree badly (`.width` reported 6.19 for a plane whose
    left and right edges are 2.48 apart), which made the first version of this
    auditor report a false off-frame error. Verify the verifier.
    """
    try:
        if not mob.get_all_points().size:
            return None
        left, right = mob.get_left()[0], mob.get_right()[0]
        bottom, top = mob.get_bottom()[1], mob.get_top()[1]
    except Exception:
        return None
    if right - left <= 0 and top - bottom <= 0:
        return None
    return (left, right, bottom, top)


def _overlap_area(a, b) -> float:
    dx = min(a[1], b[1]) - max(a[0], b[0])
    dy = min(a[3], b[3]) - max(a[2], b[2])
    return dx * dy if dx > 0 and dy > 0 else 0.0


def _leaves(mob):
    """Text-ish nodes, not descended into (a Text's glyphs are not separate)."""
    if _is_textish(mob):
        yield mob
        return
    for sub in mob.submobjects:
        yield from _leaves(sub)


class Compose:
    """Mixin: composition auditing on every hold, when MANIM_AUDIT is set."""

    #: set False on a scene that legitimately overlaps text (rare)
    AUDIT_OVERLAPS = True

    def audit(self, label: str = "") -> list[str]:
        if not os.environ.get("MANIM_AUDIT"):
            return []

        issues: list[str] = []
        texts = []
        for mob in self.mobjects:
            texts.extend(_leaves(mob))

        # 1. Anything reaching past the frame is clipped for the viewer.
        for mob in self.mobjects:
            box = _box(mob)
            if box is None:
                continue
            if (box[0] < -FRAME_W / 2 + EDGE_MARGIN
                    or box[1] > FRAME_W / 2 - EDGE_MARGIN
                    or box[2] < -FRAME_H / 2 + EDGE_MARGIN
                    or box[3] > FRAME_H / 2 - EDGE_MARGIN):
                issues.append(
                    f"off-frame: {_describe(mob)} "
                    f"x[{box[0]:.2f},{box[1]:.2f}] y[{box[2]:.2f},{box[3]:.2f}]")

        # 2. Two pieces of text on top of each other is always a bug.
        if self.AUDIT_OVERLAPS:
            boxed = [(m, _box(m)) for m in texts]
            boxed = [(m, b) for m, b in boxed if b]
            for i in range(len(boxed)):
                for j in range(i + 1, len(boxed)):
                    area = _overlap_area(boxed[i][1], boxed[j][1])
                    if area > OVERLAP_AREA:
                        issues.append(
                            f"text overlap ({area:.2f}): "
                            f"{_describe(boxed[i][0])} / {_describe(boxed[j][0])}")

        # 3. Text that had to be shrunk hard to fit is text that is too long.
        # Measured glyph height is a bad proxy here ("1" and "polarization"
        # differ by more than any shrink does), so use the factor the
        # typography helpers actually applied.
        for m in texts:
            shrink = getattr(m, "_typography_shrink", 1.0)
            if shrink < 0.8:
                issues.append(
                    f"shrunk to {shrink:.0%} to fit: {_describe(m)} "
                    f"(shorten it or add a line break)")

        for issue in issues:
            print(f"[audit] {type(self).__name__} @{label}: {issue}",
                  file=sys.stderr)
        return issues

    # Holds are what the viewer reads, so that is where composition matters.
    def wait(self, duration=1.0, *args, **kwargs):
        try:
            t = f"{self.renderer.time:.1f}s"
        except Exception:
            t = "?"
        self.audit(t)
        return super().wait(duration, *args, **kwargs)


def _describe(mob) -> str:
    name = type(mob).__name__
    for attr in ("text", "tex_string"):
        val = getattr(mob, attr, None)
        if isinstance(val, str) and val.strip():
            return f"{name}({val.strip()[:34]!r})"
    return name
