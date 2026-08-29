# TODO: Validate
"""Rebuilds PlaylistModel."""

from __future__ import annotations

import logging

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing, load_ids, rebuild_model
from yt_dlapi import YTDLAPI

PLAYLIST_IDS = load_ids("PlaylistModel")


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
    rebuild_model(FILES_PATH, YT_DLAPI_PATH, "PlaylistModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_playlist(YTDLAPI())
