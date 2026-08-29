# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.utils import RecordedEndpoint
from yt_dlapi.exceptions import PlaylistNotFoundError
from yt_dlapi.playlist.models import PlaylistModel

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

PLAYLIST_IDS = [
    # https://www.youtube.com/playlist?list=PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh
    pytest.param(
        "PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh",
        id="a playlist on jawed's channel",
    ),
]


class PlaylistTest(RecordedEndpoint):
    MODEL = PlaylistModel
    IGNORED = (
        "PlaylistModel.thumbnails",
        "PlaylistModel.epoch",
        "PlaylistModel.field_version",
    )
    SAME_TYPE = ("PlaylistModel.playlist_count",)
    LESS_THAN_OR_EQUAL = ("PlaylistModel.view_count",)


# TODO: Validate
@pytest.mark.parametrize("playlist_id", PLAYLIST_IDS)
def test_download(client: YTDLAPI, playlist_id: str) -> None:
    PlaylistTest.download_test(
        playlist_id,
        lambda: client.playlist.download(playlist_id),
    )


# TODO: Validate
@pytest.mark.parametrize("playlist_id", PLAYLIST_IDS)
def test_parse(client: YTDLAPI, playlist_id: str) -> None:
    data = client.playlist.load(PlaylistTest.recorded_content(playlist_id))
    assert data.id == playlist_id
    assert data.title == "YouTube"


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
    PlaylistTest.error_test(
        playlist_id,
        lambda: client.playlist.download(playlist_id),
        PlaylistNotFoundError,
    )
