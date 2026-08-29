# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.utils import RecordedEndpoint
from yt_dlapi.exceptions import PlaylistNotFoundError
from yt_dlapi.playlist_videos.models import PlaylistVideosModel

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

PLAYLIST_IDS = [
    # https://www.youtube.com/playlist?list=PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh
    pytest.param(
        "PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh",
        id="a playlist on jawed's channel",
    ),
    # Everything jawed posted, which YouTube keeps as a playlist like any other.
    pytest.param("UU4QobU6STFB0P71PMvOGN5A", id="jawed's uploads"),
]


class PlaylistVideosTest(RecordedEndpoint):
    MODEL = PlaylistVideosModel
    IGNORED = (
        "PlaylistVideosModel.thumbnails",
        "PlaylistVideosModel.epoch",
        "PlaylistVideosModel.field_version",
        "Entry.thumbnails",
    )
    SAME_TYPE = ("PlaylistVideosModel.playlist_count",)
    LESS_THAN_OR_EQUAL = ("PlaylistVideosModel.view_count",)


# TODO: Validate
@pytest.mark.parametrize("playlist_id", PLAYLIST_IDS)
def test_download(client: YTDLAPI, playlist_id: str) -> None:
    PlaylistVideosTest.download_test(
        playlist_id,
        lambda: client.playlist_videos.download(playlist_id),
    )


# TODO: Validate
@pytest.mark.parametrize("playlist_id", PLAYLIST_IDS)
def test_parse(client: YTDLAPI, playlist_id: str) -> None:
    data = client.playlist_videos.load(
        PlaylistVideosTest.recorded_content(playlist_id),
    )
    assert data.id == playlist_id
    assert data.entries


# TODO: Validate
@pytest.mark.parametrize(
    "playlist_id",
    [
        pytest.param(
            "PLaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
            id="playlist that does not exist",
        ),
    ],
)
def test_download_invalid(client: YTDLAPI, playlist_id: str) -> None:
    PlaylistVideosTest.error_test(
        playlist_id,
        lambda: client.playlist_videos.download(playlist_id),
        PlaylistNotFoundError,
    )
