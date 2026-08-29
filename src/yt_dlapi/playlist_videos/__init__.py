# TODO: Validate
"""Contains the PlaylistVideos class."""

from __future__ import annotations

import json
from logging import NullHandler, getLogger

from yt_dlapi.base_api_endpoint import BaseEndpoint
from yt_dlapi.exceptions import (
    InvalidFileError,
    PlaylistNotFoundError,
    ResourceNotFoundError,
)
from yt_dlapi.playlist_videos.models import PlaylistVideosModel, model_validate_json

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class PlaylistVideos(BaseEndpoint):
    """Manage the playlist videos file.

    Each video is listed rather than downloaded, so a row carries what is
    needed to show it and to go and get the rest with `client.video`.

    Source: https://www.youtube.com/playlist?list={playlist_id}
    """

    # TODO: Validate
    def __call__(self, playlist_id: str) -> PlaylistVideosModel:
        """Look the playlist videos up and return the model they are read into."""
        log_id = self.get_log_id(self.__call__, locals())
        return self.load(self.download(playlist_id), log_id)

    # TODO: Validate
    def download(self, playlist_id: str) -> str:
        """Download the playlist videos file.

        Args:
            playlist_id: A playlist id (`PL...`), or a channel's uploads
                playlist id (`UU...`), which lists everything that channel
                posted.
        """
        log_id = self.get_log_id(self.download, locals())
        url = f"https://www.youtube.com/playlist?list={playlist_id}"
        try:
            response = self._client.download(
                url,
                log_id,
                process=True,
                extract_flat=True,
            )
        except ResourceNotFoundError as err:
            raise PlaylistNotFoundError(playlist_id, err.url, err.response) from err
        return self._validate_download(response, playlist_id)

    # TODO: Validate
    def _validate_download(self, response: str, playlist_id: str) -> str:
        if json.loads(response).get("id") != playlist_id:
            raise InvalidFileError(field="id", expected=playlist_id, response=response)
        return response

    # TODO: Validate
    def load(self, data: str, log_id: str = "") -> PlaylistVideosModel:
        """Read a downloaded playlist videos file into its model."""
        return model_validate_json(data, log_id or self.default_log_id)
