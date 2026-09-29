# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from yt_dlapi.exceptions import PlaylistNotFoundError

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


# TODO: Validate
@pytest.mark.parametrize("playlist_id", PLAYLIST_IDS)
def test_download(client: YTDLAPI, playlist_id: str) -> None:
    videos = client.playlist_videos(playlist_id)
    assert videos.id == playlist_id
    assert videos.entries


# TODO: Validate
def test_download_invalid(client: YTDLAPI) -> None:
    with pytest.raises(PlaylistNotFoundError):
        client.playlist_videos.download("PLaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
