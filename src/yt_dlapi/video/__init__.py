# TODO: Validate
"""Contains the Video class."""

from __future__ import annotations

import json
from logging import NullHandler, getLogger

from yt_dlapi.base_api_endpoint import BaseEndpoint
from yt_dlapi.exceptions import (
    InvalidFileError,
    ResourceNotFoundError,
    VideoNotFoundError,
)
from yt_dlapi.video.models import VideoModel, model_validate_json

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class Video(BaseEndpoint):
    """Manage the video file.

    Source: https://www.youtube.com/watch?v={video_id}
    """

    # TODO: Validate
    def __call__(self, video_id: str) -> VideoModel:
        """Look the video up and return the model it is read into."""
        log_id = self.get_log_id(self.__call__, locals())
        return self.load(self.download(video_id), log_id)

    # TODO: Validate
    def download(self, video_id: str) -> str:
        """Download the video file."""
        log_id = self.get_log_id(self.download, locals())
        url = f"https://www.youtube.com/watch?v={video_id}"
        try:
            response = self._client.download(url, log_id)
        except ResourceNotFoundError as err:
            raise VideoNotFoundError(video_id, err.url, err.response) from err
        return self._validate_download(response, video_id)

    # TODO: Validate
    def _validate_download(self, response: str, video_id: str) -> str:
        if json.loads(response).get("id") != video_id:
            raise InvalidFileError(field="id", expected=video_id, response=response)
        return response

    # TODO: Validate
    def load(self, data: str, log_id: str = "") -> VideoModel:
        """Read a downloaded video file into its model."""
        return model_validate_json(data, log_id or self.default_log_id)
