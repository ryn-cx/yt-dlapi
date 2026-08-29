# TODO: Validate
"""Rebuilds PlaylistVideosModel."""

from __future__ import annotations

import logging

from good_ass_pydantic_integrator import generate_model

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing
from yt_dlapi import YTDLAPI

PLAYLIST_IDS = [
    "PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh",
    "UU4QobU6STFB0P71PMvOGN5A",
]
"""A playlist on jawed's channel, and everything jawed posted."""


# TODO: Validate
def generate_playlist_videos(client: YTDLAPI) -> None:
    """Rebuild PlaylistVideosModel."""
    for playlist_id in PLAYLIST_IDS:
        download_if_missing(
            FILES_PATH,
            "PlaylistVideosModel",
            playlist_id,
            lambda playlist_id=playlist_id: client.playlist_videos.download(
                playlist_id,
            ),
        )
    generate_model(FILES_PATH, YT_DLAPI_PATH, "PlaylistVideosModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_playlist_videos(YTDLAPI())
