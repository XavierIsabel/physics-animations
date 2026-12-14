"""Test setup shared by every test module."""

import pytest
from manim import config


@pytest.fixture(autouse=True, scope="session")
def _manim_media_dir(tmp_path_factory):
    # Tests that build MathTex need a writable media/Tex directory. A fresh
    # clone has no media/ folder, so point Manim at a temporary one.
    config.media_dir = str(tmp_path_factory.mktemp("media"))
