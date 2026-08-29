# TODO: Validate
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.utils import RecordedEndpoint
from yt_dlapi.exceptions import VideoNotFoundError
from yt_dlapi.video.models import VideoModel

if TYPE_CHECKING:
    from yt_dlapi import YTDLAPI

VIDEO_IDS = [
    # https://www.youtube.com/watch?v=jNQXAC9IVRw
    pytest.param("jNQXAC9IVRw", id="me at the zoo - the first video on youtube"),
]


class VideoTest(RecordedEndpoint):
    MODEL = VideoModel
    IGNORED = (
        "VideoModel.formats",
        "VideoModel.thumbnails",
        "VideoModel.thumbnail",
        "VideoModel.automatic_captions",
        "VideoModel.subtitles",
        "VideoModel.heatmap",
        "VideoModel.epoch",
        "VideoModel.field_version",
    )
    SAME_TYPE = (
        "VideoModel.like_count",
        "VideoModel.comment_count",
        "VideoModel.channel_follower_count",
    )
    LESS_THAN_OR_EQUAL = ("VideoModel.view_count",)


# TODO: Validate
@pytest.mark.parametrize("video_id", VIDEO_IDS)
def test_download(client: YTDLAPI, video_id: str) -> None:
    VideoTest.download_test(video_id, lambda: client.video.download(video_id))


# TODO: Validate
@pytest.mark.parametrize("video_id", VIDEO_IDS)
def test_parse(client: YTDLAPI, video_id: str) -> None:
    data = client.video.load(VideoTest.recorded_content(video_id))
    assert data.id == video_id
    assert data.title == "Me at the zoo"


# TODO: Validate
@pytest.mark.parametrize(
    "video_id",
    [pytest.param("aaaaaaaaaaa", id="video that does not exist")],
)
def test_download_invalid(client: YTDLAPI, video_id: str) -> None:
    VideoTest.error_test(
        video_id,
        lambda: client.video.download(video_id),
        VideoNotFoundError,
    )
