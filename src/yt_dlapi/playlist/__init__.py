# TODO: Validate
"""Contains the Playlist class."""

from __future__ import annotations

import json
from logging import NullHandler, getLogger

from yt_dlapi.base_api_endpoint import BaseEndpoint
from yt_dlapi.exceptions import (
    InvalidFileError,
    PlaylistNotFoundError,
    ResourceNotFoundError,
)
from yt_dlapi.playlist.models import PlaylistModel, model_validate_json

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class Playlist(BaseEndpoint):
    """Manage the playlist file.

    The videos on the playlist are `client.playlist_videos`, which is a second
    download because listing them costs more than reading the page does.

    Source: https://www.youtube.com/playlist?list={playlist_id}
    """

    # TODO: Validate
    def __call__(self, playlist_id: str) -> PlaylistModel:
        """Look the playlist up and return the model it is read into."""
        log_id = self.get_log_id(self.__call__, locals())
        return self.load(self.download(playlist_id), log_id)

    # TODO: Validate
    def download(self, playlist_id: str) -> str:
        """Download the playlist file."""
        log_id = self.get_log_id(self.download, locals())
        url = f"https://www.youtube.com/playlist?list={playlist_id}"
        try:
            response = self._client.download(url, log_id)
        except ResourceNotFoundError as err:
            raise PlaylistNotFoundError(playlist_id, err.url, err.response) from err
        return self._validate_download(response, playlist_id)

    # TODO: Validate
    def _validate_download(self, response: str, playlist_id: str) -> str:
        if json.loads(response).get("id") != playlist_id:
            raise InvalidFileError(field="id", expected=playlist_id, response=response)
        return response

    # TODO: Validate
    def load(self, data: str, log_id: str = "") -> PlaylistModel:
        """Read a downloaded playlist file into its model."""
        return model_validate_json(data, log_id or self.default_log_id)
