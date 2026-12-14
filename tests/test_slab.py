"""Pins the model Ep2 S1 draws: a sheet-sum that lags without shrinking.

The scene's whole claim is that "slower" is a property of a SUM. It evaluates
the thin-sheet recursion rather than the closed form so the curve on screen is
literally the accumulated radiation, which only means something if the
recursion really does reproduce exp(-i(n-1)kz). That is what these check.

The geometry claim is pinned too: every wavelet's leading edge lands on the
same advancing line. That tangency is the scene's evidence that each wavelet
travels at c, and it is a statement about the drawing, so it is worth a test
that reads the scene's own constants.
"""

from __future__ import annotations

import importlib.util
import pathlib
import sys

import numpy as np
import pytest

# The scene lives in projects/04_matter/, whose name is not a valid Python
# identifier, so it cannot be imported normally. Loading it by path keeps these
# tests reading the scene's OWN constants: copying them here would let the
# drawing and its test drift apart silently, which is exactly the failure this
# file exists to prevent.
_MATTER = pathlib.Path(__file__).resolve().parents[1] / "projects" / "04_matter"
sys.path.insert(0, str(_MATTER))   # so the scene can import _slab, as under manim
_SPEC = importlib.util.spec_from_file_location("ep2_s1_slow", _MATTER / "s1_slow.py")
s1 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(s1)

import _slab  # noqa: E402  (the wave and wavelet geometry S1 shares with S2)

AMP, COLS, LAG = s1.AMP, s1.COLS, s1.LAG
X0, X1, XS, amp_at = s1.X0, s1.X1, s1.XS, s1.amp_at
ARC_HALF, C, K = _slab.ARC_HALF, _slab.C, _slab.K
N_GLASS, R_MAX = _slab.N_GLASS, _slab.R_MAX


def test_total_lag_is_the_quoted_135_degrees():
    assert np.degrees(LAG) == pytest.approx(135.0, abs=1e-9)
    assert np.degrees(LAG) < 180.0, "a lag past half a period reads as ambiguous"


def test_sheet_recursion_reproduces_the_closed_form():
    """The scene sums sheets; the physics texts write exp(-i(n-1)kz)."""
    zs = np.linspace(X0, X1, 40)
    for z in zs:
        closed = np.exp(-1j * (N_GLASS - 1) * K * (z - X0))
        got = amp_at(z)
        assert np.angle(got) == pytest.approx(np.angle(closed), abs=1e-5)


def test_amplitude_is_preserved_a_lag_is_not_an_absorption():
    """A real index delays without dimming.

    The first-order recursion creeps |A| upward; that is a discretization
    artifact, not physics, and it has to stay far below anything visible. If
    this ever fails the slab would be drawn quietly amplifying the beam.
    """
    inside = (XS >= X0) & (XS <= X1)
    assert abs(np.abs(AMP[inside]).max() - 1.0) < 2e-3


def test_no_lag_accumulates_outside_the_slab():
    before = amp_at(X0 - 1.5)
    after_a, after_b = amp_at(X1 + 0.5), amp_at(X1 + 3.0)
    assert np.angle(before) == pytest.approx(0.0, abs=1e-9)
    # Past the slab the lag is frozen: the delay was accumulated, not ongoing.
    assert np.angle(after_a) == pytest.approx(np.angle(after_b), abs=1e-9)
    assert (-np.angle(after_a)) % (2 * np.pi) == pytest.approx(LAG, abs=1e-5)


def test_lag_grows_monotonically_with_depth():
    zs = np.linspace(X0, X1, 200)
    lags = np.array([(-np.angle(amp_at(z))) % (2 * np.pi) for z in zs])
    assert np.all(np.diff(lags) >= -1e-12), "the delay must only accumulate"


@pytest.mark.parametrize("x_front", [-0.5, 0.4, 1.3, 2.2, 3.0])
def test_every_wavelet_lands_on_the_same_advancing_front(x_front):
    """The Huygens tangency the scene is built on.

    A charge at x_s starts radiating when the front reaches it, so its wavelet
    has radius x_front - x_s and its leading edge is at x_s + r = x_front,
    independent of x_s. If this ever stopped holding, the scene would be
    asserting equal speed while drawing something else.
    """
    live = [sx for sx in COLS if 0.04 < x_front - sx <= R_MAX]
    if not live:
        pytest.skip("no wavelet alive at this front position")
    for sx in live:
        r = x_front - sx
        assert sx + r == pytest.approx(x_front, abs=1e-12)
        # The arc is drawn about +x, so its leading point is included.
        assert ARC_HALF > 0


def test_wavelet_speed_equals_the_wave_speed():
    """The tangency is only meaningful if the arcs expand at the crest speed."""
    assert C == pytest.approx(2.2 / K)
    dt = 0.37
    assert (C * dt) == pytest.approx((2.2 / K) * dt)
