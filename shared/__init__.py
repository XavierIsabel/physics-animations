"""Shared building blocks for all animation projects in this repo.

Usage from any project scene:

    from shared.scenes import BaseScene
    from shared import theme
    from shared.mobjects import LabeledDot, Card

Everything is styled with `shared.theme`, so changing colors/fonts there
re-skins every animation at once.
"""

from . import mobjects, scenes, theme

__all__ = ["theme", "mobjects", "scenes"]
