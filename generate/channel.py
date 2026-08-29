# TODO: Validate
"""Rebuilds ChannelModel."""

from __future__ import annotations

import logging

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing, load_ids, rebuild_model
from yt_dlapi import YTDLAPI

CHANNELS = load_ids("ChannelModel")
"""jawed, who posted the first video on YouTube, by id and by handle."""


# TODO: Validate
def generate_channel(client: YTDLAPI) -> None:
    """Rebuild ChannelModel."""
    for channel in CHANNELS:
        download_if_missing(
            FILES_PATH,
            "ChannelModel",
            channel,
            lambda channel=channel: client.channel.download(channel),
        )
    rebuild_model(FILES_PATH, YT_DLAPI_PATH, "ChannelModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_channel(YTDLAPI())
