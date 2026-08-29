# TODO: Validate
"""Contains the ChannelPlaylists class."""

from __future__ import annotations

from logging import NullHandler, getLogger

from yt_dlapi.channel_base import BaseChannel
from yt_dlapi.channel_playlists.models import ChannelPlaylistsModel, model_validate_json

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class ChannelPlaylists(BaseChannel[ChannelPlaylistsModel]):
    """Manage the channel playlists file.

    A channel that made no playlists answers with a tab listing nothing, which
    is a download like any other rather than an error.

    Source: https://www.youtube.com/@{handle}/playlists
    """

    MODEL = ChannelPlaylistsModel
    LOAD = staticmethod(model_validate_json)
    tab = "playlists"
    listing = True
