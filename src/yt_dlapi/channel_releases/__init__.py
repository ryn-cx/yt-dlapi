# TODO: Validate
"""Contains the ChannelReleases class."""

from __future__ import annotations

from logging import NullHandler, getLogger

from yt_dlapi.channel_base import BaseChannel
from yt_dlapi.channel_releases.models import ChannelReleasesModel, model_validate_json

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class ChannelReleases(BaseChannel[ChannelReleasesModel]):
    """Manage the channel releases file.

    A release is an album or a single, which YouTube keeps as a playlist, so
    `client.playlist_videos` lists the tracks on one.

    Source: https://www.youtube.com/@{handle}/releases
    """

    MODEL = ChannelReleasesModel
    LOAD = staticmethod(model_validate_json)
    tab = "releases"
    listing = True
