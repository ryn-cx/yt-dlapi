# TODO: Validate
"""Rebuilds PlaylistModel."""

from __future__ import annotations

import logging

from good_ass_pydantic_integrator import generate_model

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing
from yt_dlapi import YTDLAPI

PLAYLIST_IDS = [
    "PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh",
]


# TODO: Validate
def generate_playlist(client: YTDLAPI) -> None:
    """Rebuild PlaylistModel."""
    for playlist_id in PLAYLIST_IDS:
        download_if_missing(
            FILES_PATH,
            "PlaylistModel",
            playlist_id,
            lambda playlist_id=playlist_id: client.playlist.download(playlist_id),
        )
    generate_model(FILES_PATH, YT_DLAPI_PATH, "PlaylistModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_playlist(YTDLAPI())
