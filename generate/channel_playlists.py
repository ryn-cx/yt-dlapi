# TODO: Validate
"""Rebuilds ChannelPlaylistsModel."""

from __future__ import annotations

import logging

from good_ass_pydantic_integrator import generate_model

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing
from yt_dlapi import YTDLAPI

CHANNELS = [
    "jawed",
]


# TODO: Validate
def generate_channel_playlists(client: YTDLAPI) -> None:
    """Rebuild ChannelPlaylistsModel."""
    for channel in CHANNELS:
        download_if_missing(
            FILES_PATH,
            "ChannelPlaylistsModel",
            channel,
            lambda channel=channel: client.channel_playlists.download(channel),
        )
    generate_model(FILES_PATH, YT_DLAPI_PATH, "ChannelPlaylistsModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_channel_playlists(YTDLAPI())
