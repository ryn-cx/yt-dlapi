# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.utils import RecordedEndpoint
from yt_dlapi.channel.models import ChannelModel
from yt_dlapi.exceptions import ChannelNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

CHANNEL_ID = "UC4QobU6STFB0P71PMvOGN5A"
"""The channel of jawed, who posted the first video on YouTube."""

CHANNELS = [
    pytest.param("jawed", id="jawed by handle"),
    pytest.param(CHANNEL_ID, id="jawed by channel id"),
]


class ChannelTest(RecordedEndpoint):
    MODEL = ChannelModel
    IGNORED = (
        "ChannelModel.thumbnails",
        "ChannelModel.epoch",
        "ChannelModel.field_version",
    )
    SAME_TYPE = ("ChannelModel.channel_follower_count",)


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_download(client: YTDLAPI, channel: str) -> None:
    ChannelTest.download_test(channel, lambda: client.channel.download(channel))


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_parse(client: YTDLAPI, channel: str) -> None:
    data = client.channel.load(ChannelTest.recorded_content(channel))
    assert data.channel_id == CHANNEL_ID
    assert data.uploader_id == "@jawed"


# TODO: Validate
@pytest.mark.parametrize(
    "channel",
    [pytest.param("UCaaaaaaaaaaaaaaaaaaaaaa", id="channel that does not exist")],
)
def test_download_invalid(client: YTDLAPI, channel: str) -> None:
    ChannelTest.error_test(
        channel,
        lambda: client.channel.download(channel),
        ChannelNotFoundError,
    )
