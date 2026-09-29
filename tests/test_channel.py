# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from yt_dlapi.exceptions import ChannelNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

CHANNEL_ID = "UC4QobU6STFB0P71PMvOGN5A"
"""The channel of jawed, who posted the first video on YouTube."""

CHANNELS = [
    pytest.param("jawed", id="jawed by handle"),
    pytest.param(CHANNEL_ID, id="jawed by channel id"),
]


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_download(client: YTDLAPI, channel: str) -> None:
    downloaded = client.channel(channel)
    assert downloaded.channel_id == CHANNEL_ID
    assert downloaded.uploader_id == "@jawed"


# TODO: Validate
def test_download_invalid(client: YTDLAPI) -> None:
    with pytest.raises(ChannelNotFoundError):
        client.channel.download("UCaaaaaaaaaaaaaaaaaaaaaa")
