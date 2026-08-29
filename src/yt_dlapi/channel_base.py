# TODO: Validate
"""Contains the BaseChannel class."""

from __future__ import annotations

import json
from logging import NullHandler, getLogger
from typing import TYPE_CHECKING

from pydantic import BaseModel

from yt_dlapi.base_api_endpoint import BaseEndpoint
from yt_dlapi.exceptions import (
    ChannelNotFoundError,
    InvalidFileError,
    ResourceNotFoundError,
)
from yt_dlapi.urls import channel_handle, channel_url, is_channel_id

if TYPE_CHECKING:
    from collections.abc import Callable

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class BaseChannel[T: BaseModel](BaseEndpoint):
    """Base class to manage one tab of a channel with a specific type.

    Source: https://www.youtube.com/@{handle}/{tab}
    """

    MODEL: type[T]
    """The model this endpoint reads its downloads with."""

    LOAD: Callable[[str | bytes | object, str], T]
    """The `model_validate_json` its model's module generates."""

    tab: str = ""
    """The tab of the channel that is downloaded, or `""` for the channel itself."""

    listing: bool = False
    """Whether the tab is walked as a list of what is on it."""

    # TODO: Validate
    def __call__(self, channel: str) -> T:
        """Look the channel up and return the model it is read into."""
        log_id = self.get_log_id(self.__call__, locals())
        return self.load(self.download(channel), log_id)

    # TODO: Validate
    def download(self, channel: str) -> str:
        """Download the channel file.

        Args:
            channel: A channel id (`UC...`) or a handle, with or without its `@`.
        """
        log_id = self.get_log_id(self.download, locals())
        try:
            response = self._client.download(
                channel_url(channel, self.tab),
                log_id,
                process=self.listing,
                extract_flat=self.listing,
            )
        except ResourceNotFoundError as err:
            raise ChannelNotFoundError(channel, err.url, err.response) from err
        return self._validate_download(response, channel)

    # TODO: Validate
    def _validate_download(self, response: str, channel: str) -> str:
        """Check the download is for the channel that was asked about.

        Which field says so depends on which of a channel's two names was used,
        so an id is checked against the id and a handle against the handle.
        """
        if is_channel_id(channel):
            field, expected = "channel_id", channel
        else:
            field, expected = "uploader_id", channel_handle(channel)

        if json.loads(response).get(field) != expected:
            raise InvalidFileError(field=field, expected=expected, response=response)
        return response

    # TODO: Validate
    def load(self, data: str, log_id: str = "") -> T:
        """Read a downloaded channel file into its model."""
        return type(self).LOAD(data, log_id or self.default_log_id)
