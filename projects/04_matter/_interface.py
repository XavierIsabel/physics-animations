"""Shared interface drawing for Ep2 S6 (reflection prefers) and S7 (Brewster).

Both scenes reason about one picture: a surface, three rays, and the two
families of driven charges just under it. Keeping the geometry in one place
means S7 cannot drift from S6 while claiming to be the same diagram, which
matters because S7's whole point is that one angle of S6's sweep is special.

Everything angular comes from shared.optics, so the drawing and the physics
cannot disagree.
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arrow, Circle, DashedVMobject, Dot, DoubleArrow, Line, Rectangle, VGroup,
)

from shared import optics, theme

N1, N2 = 1.0, 1.5
# Low enough, and short enough, that the reflected arrow clears the caption
# band at every angle: at HIT y = 0.55 with RAY = 2.85 the reflected ray ran up
# through the caption text near normal incidence. Arrows are not text, so the
# composition auditor cannot see this one.
HIT = np.array([-2.75, 0.15, 0.0])       # where the beam meets the surface
RAY = 2.5
SURF_L, SURF_R = -6.5, 0.9


def directions(theta):
    """Unit vectors for the three rays and the in-plane dipole axis.

    The normal is vertical, glass is below. The in-plane ("p") charges are
    driven perpendicular to the transmitted ray, which is what makes Brewster
    a statement about geometry: at theta + theta_t = 90 deg that perpendicular
    lands exactly along the reflected ray.
    """
    tt = optics.snell_angle(theta, N1, N2)
    incident = np.array([np.sin(theta), -np.cos(theta), 0.0])
    reflected = np.array([np.sin(theta), np.cos(theta), 0.0])
    transmitted = np.array([np.sin(tt), -np.cos(tt), 0.0])
    p_axis = np.array([np.cos(tt), np.sin(tt), 0.0])      # perp to transmitted
    return tt, incident, reflected, transmitted, p_axis


def surface():
    glass = Rectangle(width=SURF_R - SURF_L, height=3.1, stroke_width=0,
                      fill_color=theme.ACCENT_5, fill_opacity=0.07)
    glass.move_to([(SURF_L + SURF_R) / 2, HIT[1] - 1.55, 0])
    line = Line([SURF_L, HIT[1], 0], [SURF_R, HIT[1], 0],
                color=theme.MUTED, stroke_width=3)
    normal = DashedVMobject(Line(HIT + np.array([0, -1.5, 0]),
                                 HIT + np.array([0, 1.5, 0]),
                                 color=theme.MUTED, stroke_width=2,
                                 stroke_opacity=0.6), num_dashes=14)
    return VGroup(glass, line, normal)


def ray_group(theta, r_len=RAY):
    """Incident, reflected and transmitted rays as arrows meeting at HIT."""
    _, inc, refl, trans, _ = directions(theta)
    incident = Arrow(HIT - r_len * inc, HIT, buff=0, color=theme.ACCENT_1,
                     stroke_width=5, max_tip_length_to_length_ratio=0.11)
    reflected = Arrow(HIT, HIT + r_len * refl, buff=0, color=theme.ACCENT_2,
                      stroke_width=5, max_tip_length_to_length_ratio=0.11)
    transmitted = Arrow(HIT, HIT + r_len * trans, buff=0, color=theme.ACCENT_1,
                        stroke_width=4, max_tip_length_to_length_ratio=0.11)
    transmitted.set_opacity(0.55)
    return VGroup(incident, reflected, transmitted)


def s_dipoles(scale=1.0):
    """Charges driven ACROSS the page: drawn as the standard out-of-page mark.

    Always broadside to the reflected ray (which lies in the page), so by S4's
    null they always shine straight at it, at every angle. That is why they
    never dim and the reflection is always richer in this component.
    """
    c = HIT + np.array([0.0, -0.62, 0.0])
    return VGroup(
        Circle(radius=0.19 * scale, color=theme.ACCENT_2, stroke_width=4).move_to(c),
        Dot(c, radius=0.055 * scale, color=theme.ACCENT_2))


def p_dipoles(theta, length=0.72):
    """Charges driven IN the page, perpendicular to the transmitted ray."""
    _, _, _, _, axis = directions(theta)
    c = HIT + np.array([0.0, -0.62, 0.0])
    return DoubleArrow(c - length * axis, c + length * axis, buff=0,
                       color=theme.NEGATIVE, stroke_width=5,
                       max_tip_length_to_length_ratio=0.16, tip_length=0.19)


def p_brightness(theta):
    """What the in-plane charges send toward the reflected ray, as intensity.

    A dipole radiates as sin^2 of the angle from its own axis, and the angle
    between the p axis and the reflected ray is 90 deg - (theta + theta_t), so
    this is cos^2(theta + theta_t) -- exactly the square of the factor that
    appears in the Fresnel ratio r_p/r_s. Pinned in tests/test_fresnel.py.
    """
    return float(optics.dipole_factor(theta, N1, N2) ** 2)
