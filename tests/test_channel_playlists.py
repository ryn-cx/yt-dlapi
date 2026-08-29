# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.utils import RecordedEndpoint
from yt_dlapi.channel_playlists.models import ChannelPlaylistsModel
from yt_dlapi.exceptions import ChannelNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

CHANNEL_ID = "UC4QobU6STFB0P71PMvOGN5A"
"""The channel of jawed, who posted the first video on YouTube."""

CHANNELS = [
    pytest.param("jawed", id="the playlists on jawed's channel"),
]


class ChannelPlaylistsTest(RecordedEndpoint):
    MODEL = ChannelPlaylistsModel
    IGNORED = (
        "ChannelPlaylistsModel.thumbnails",
        "ChannelPlaylistsModel.epoch",
        "ChannelPlaylistsModel.field_version",
        "Entry.thumbnails",
    )
    SAME_TYPE = ("ChannelPlaylistsModel.channel_follower_count",)


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_download(client: YTDLAPI, channel: str) -> None:
    ChannelPlaylistsTest.download_test(
        channel,
        lambda: client.channel_playlists.download(channel),
    )


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_parse(client: YTDLAPI, channel: str) -> None:
    data = client.channel_playlists.load(
        ChannelPlaylistsTest.recorded_content(channel),
    )
    assert data.channel_id == CHANNEL_ID
    assert data.entries


# TODO: Validate
@pytest.mark.parametrize(
    "channel",
    [pytest.param("UCaaaaaaaaaaaaaaaaaaaaaa", id="channel that does not exist")],
)
def test_download_invalid(client: YTDLAPI, channel: str) -> None:
    ChannelPlaylistsTest.error_test(
        channel,
        lambda: client.channel_playlists.download(channel),
        ChannelNotFoundError,
    )
