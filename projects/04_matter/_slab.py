"""The slab of driven charges that Ep2 S1 and S2 both draw.

S2 is the backward half of S1's picture, so the wave, the lattice rows and the
look of a wavelet are defined once here and the two scenes cannot drift apart.
Scenes import it as `import _slab` (S1's numbers are pinned by tests/test_slab.py).
"""

from __future__ import annotations

import numpy as np
from manim import Arc, VGroup

from shared import theme

LAM = 4.0                     # wavelength, screen units
K = 2 * np.pi / LAM
OMEGA = 2.2                   # rad/s on screen -> crests move at OMEGA/K
C = OMEGA / K                 # 1.910 units/s
N_GLASS = 1.5
XL, XR = -6.6, 6.6            # drawn extent

# Physical strip (mechanism) sits above the field plot (consequence), sharing
# one x axis, so depth into the slab reads straight down onto what it causes.
SLAB_LO, SLAB_HI = 0.45, 1.95
BASE_Y, AMP_Y = -1.5, 0.85
ROWS = np.array([0.85, 1.20, 1.55])

# A wavelet has to LOOK like a spreading circle. At +-40 deg an arc is nearly
# straight and the whole family read as vertical dashes hugging the front line,
# which is the one thing this beat must not look like. +-60 deg curves visibly;
# the radius and the row/column spacing are then set so three columns are alive
# at S1's pause and the tallest arc still clears the caption.
R_MAX = 1.15
ARC_HALF = 60 * np.pi / 180
MIN_RADIUS = 0.04             # a wavelet this young is a dot, not an arc


def wavelet_arcs(front_x, columns, opening=+1):
    """Wavelets of every charge in `columns`, opening right (+1) or left (-1).

    A charge starts radiating when the front reaches it, so its wavelet has
    radius front_x - x_source: every forward arc is tangent to the front.
    Wavelets fade as they grow and are culled past R_MAX.
    """
    start = -ARC_HALF if opening > 0 else np.pi - ARC_HALF
    arcs = VGroup()
    for sx in columns:
        r = front_x - sx
        if r <= MIN_RADIUS or r > R_MAX:
            continue
        for sy in ROWS:
            arcs.add(Arc(radius=r, start_angle=start, angle=2 * ARC_HALF,
                         arc_center=[sx, sy, 0], color=theme.ACCENT_2,
                         stroke_width=4.0,
                         stroke_opacity=max(0.25, 0.95 * (1 - r / R_MAX))))
    return arcs
