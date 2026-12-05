#!/usr/bin/env python3
"""Resolve bundled assets in a source checkout, wheel install, uvx, or npm bundle."""
from __future__ import annotations

import sys
from pathlib import Path


PROJECT_NAME = "ai-platform-learning"


def asset_path(*parts):
    source_candidate = Path(__file__).resolve().parent.parent.joinpath(*parts)
    if source_candidate.exists():
        return source_candidate
    return Path(sys.prefix).resolve().joinpath("share", PROJECT_NAME, *parts)
