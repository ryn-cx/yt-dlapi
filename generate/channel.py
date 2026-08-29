# TODO: Validate
"""Rebuilds ChannelModel."""

from __future__ import annotations

import logging

from good_ass_pydantic_integrator import generate_model

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing
from yt_dlapi import YTDLAPI

CHANNELS = [
    "UC4QobU6STFB0P71PMvOGN5A",
    "jawed",
]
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
    generate_model(FILES_PATH, YT_DLAPI_PATH, "ChannelModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_channel(YTDLAPI())
