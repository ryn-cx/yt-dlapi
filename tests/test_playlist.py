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
]


# TODO: Validate
@pytest.mark.parametrize("playlist_id", PLAYLIST_IDS)
def test_download(client: YTDLAPI, playlist_id: str) -> None:
    playlist = client.playlist(playlist_id)
    assert playlist.id == playlist_id
    assert playlist.title == "YouTube"


# TODO: Validate
def test_download_invalid(client: YTDLAPI) -> None:
    with pytest.raises(PlaylistNotFoundError):
        client.playlist.download("PLaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
