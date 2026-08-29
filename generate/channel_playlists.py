# TODO: Validate
"""Rebuilds ChannelPlaylistsModel."""

from __future__ import annotations

import logging

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing, load_ids, rebuild_model
from yt_dlapi import YTDLAPI

CHANNELS = load_ids("ChannelPlaylistsModel")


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
    rebuild_model(FILES_PATH, YT_DLAPI_PATH, "ChannelPlaylistsModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_channel_playlists(YTDLAPI())
