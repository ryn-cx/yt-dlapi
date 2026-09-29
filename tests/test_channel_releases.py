# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from yt_dlapi.exceptions import ChannelNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

CHANNELS = [
    pytest.param("@kendricklamar", id="the releases on kendrick lamar's channel"),
]


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_download(client: YTDLAPI, channel: str) -> None:
    releases = client.channel_releases(channel)
    assert releases.uploader_id == "@kendricklamar"
    assert releases.entries


# TODO: Validate
def test_download_invalid(client: YTDLAPI) -> None:
    with pytest.raises(ChannelNotFoundError):
        client.channel_releases.download("UCaaaaaaaaaaaaaaaaaaaaaa")
