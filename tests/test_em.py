import numpy as np
import pytest
from shared import theme


def test_depth_opacity_clamps():
    assert theme.depth_opacity(-100) == pytest.approx(theme.depth_opacity(-3.0))
    assert theme.depth_opacity(100) == pytest.approx(theme.depth_opacity(3.0))


def test_depth_opacity_monotonic():
    assert theme.depth_opacity(-3.0) < theme.depth_opacity(3.0)
    assert theme.depth_opacity(3.0) == pytest.approx(1.0)
