# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from yt_dlapi.exceptions import VideoNotFoundError

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

VIDEO_IDS = [
    # https://www.youtube.com/watch?v=jNQXAC9IVRw
    pytest.param("jNQXAC9IVRw", id="me at the zoo - the first video on youtube"),
]


# TODO: Validate
@pytest.mark.parametrize("video_id", VIDEO_IDS)
def test_download(client: YTDLAPI, video_id: str) -> None:
    video = client.video(video_id)
    assert video.id == video_id
    assert video.title == "Me at the zoo"


# TODO: Validate
def test_download_invalid(client: YTDLAPI) -> None:
    with pytest.raises(VideoNotFoundError):
        client.video.download("aaaaaaaaaaa")
