# ruff: noqa: D100
from typing import TYPE_CHECKING

from good_ass_pydantic_integrator import load

from .optional_models import ChannelPlaylistsModel as OptionalModel
from .strict_models import ChannelPlaylistsModel as StrictModel

if TYPE_CHECKING:
    from .strict_models import (
        ChannelPlaylistsModel,
        Entry,
        FieldVersion,
        Thumbnail,
        Thumbnail1,
    )
else:
    from .optional_models import (
        ChannelPlaylistsModel,
        Entry,
        FieldVersion,
        Thumbnail,
        Thumbnail1,
    )

__all__ = [
    "ChannelPlaylistsModel",
    "Entry",
    "FieldVersion",
    "Thumbnail",
    "Thumbnail1",
    "model_validate_json",
]


def model_validate_json(data: str | bytes | object, log_id: str) -> ChannelPlaylistsModel:
    """Read a downloaded file into ChannelPlaylistsModel."""
    return load.model_validate_json(StrictModel, OptionalModel, data, log_id)
