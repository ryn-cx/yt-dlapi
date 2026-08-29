# TODO: Validate
"""Rebuilds VideoModel."""

from __future__ import annotations

import logging

from good_ass_pydantic_integrator import generate_model

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing
from yt_dlapi import YTDLAPI

VIDEO_IDS = [
    "jNQXAC9IVRw",
]


# TODO: Validate
def generate_video(client: YTDLAPI) -> None:
    """Rebuild VideoModel."""
    for video_id in VIDEO_IDS:
        download_if_missing(
            FILES_PATH,
            "VideoModel",
            video_id,
            lambda video_id=video_id: client.video.download(video_id),
        )
    generate_model(FILES_PATH, YT_DLAPI_PATH, "VideoModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_video(YTDLAPI())
