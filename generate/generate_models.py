from __future__ import annotations

import logging

from good_ass_pydantic_integrator.recordings import generate_all

import generate
from yt_dlapi import YTDLAPI

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_all(generate, YTDLAPI())
