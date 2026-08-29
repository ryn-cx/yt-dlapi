# TODO: Validate
"""Contains the Channel class."""

from __future__ import annotations

from logging import NullHandler, getLogger

from yt_dlapi.channel.models import ChannelModel, model_validate_json
from yt_dlapi.channel_base import BaseChannel

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class Channel(BaseChannel[ChannelModel]):
    """Manage the channel file.

    Source: https://www.youtube.com/@{handle}
    """

    MODEL = ChannelModel
    LOAD = staticmethod(model_validate_json)
