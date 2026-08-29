# TODO: Validate
"""Rebuilds ChannelReleasesModel."""

from __future__ import annotations

import logging

from good_ass_pydantic_integrator import generate_model

from generate.constants import FILES_PATH, YT_DLAPI_PATH
from generate.utils import download_if_missing
from yt_dlapi import YTDLAPI

CHANNELS = [
    "@kendricklamar",
]


# TODO: Validate
def generate_channel_releases(client: YTDLAPI) -> None:
    """Rebuild ChannelReleasesModel."""
    for channel in CHANNELS:
        download_if_missing(
            FILES_PATH,
            "ChannelReleasesModel",
            channel,
            lambda channel=channel: client.channel_releases.download(channel),
        )
    generate_model(FILES_PATH, YT_DLAPI_PATH, "ChannelReleasesModel")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_channel_releases(YTDLAPI())
