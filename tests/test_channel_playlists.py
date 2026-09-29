# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from yt_dlapi.exceptions import ChannelNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

CHANNEL_ID = "UC4QobU6STFB0P71PMvOGN5A"
"""The channel of jawed, who posted the first video on YouTube."""

CHANNELS = [pytest.param("jawed", id="the playlists on jawed's channel")]


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_download(client: YTDLAPI, channel: str) -> None:
    playlists = client.channel_playlists(channel)
    assert playlists.channel_id == CHANNEL_ID
    assert playlists.entries


# TODO: Validate
def test_download_invalid(client: YTDLAPI) -> None:
    with pytest.raises(ChannelNotFoundError):
        client.channel_playlists.download("UCaaaaaaaaaaaaaaaaaaaaaa")
