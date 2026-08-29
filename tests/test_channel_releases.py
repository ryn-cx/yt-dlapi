# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.utils import RecordedEndpoint
from yt_dlapi.channel_releases.models import ChannelReleasesModel
from yt_dlapi.exceptions import ChannelNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

CHANNELS = [
    pytest.param("@kendricklamar", id="the releases on kendrick lamar's channel"),
]


class ChannelReleasesTest(RecordedEndpoint):
    MODEL = ChannelReleasesModel
    IGNORED = (
        "ChannelReleasesModel.thumbnails",
        "ChannelReleasesModel.epoch",
        "ChannelReleasesModel.field_version",
        # A channel keeps releasing, so what the tab lists is not the same set
        # of rows from one download to the next.
        "ChannelReleasesModel.entries",
        "ChannelReleasesModel.playlist_count",
    )
    SAME_TYPE = ("ChannelReleasesModel.channel_follower_count",)


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_download(client: YTDLAPI, channel: str) -> None:
    ChannelReleasesTest.download_test(
        channel,
        lambda: client.channel_releases.download(channel),
    )


# TODO: Validate
@pytest.mark.parametrize("channel", CHANNELS)
def test_parse(client: YTDLAPI, channel: str) -> None:
    data = client.channel_releases.load(
        ChannelReleasesTest.recorded_content(channel),
    )
    assert data.uploader_id == "@kendricklamar"
    assert data.entries


# TODO: Validate
@pytest.mark.parametrize(
    "channel",
    [pytest.param("UCaaaaaaaaaaaaaaaaaaaaaa", id="channel that does not exist")],
)
def test_download_invalid(client: YTDLAPI, channel: str) -> None:
    ChannelReleasesTest.error_test(
        channel,
        lambda: client.channel_releases.download(channel),
        ChannelNotFoundError,
    )
