# ruff: noqa: D100
from typing import TYPE_CHECKING

from good_ass_pydantic_integrator import load

from .optional_models import ChannelReleasesModel as OptionalModel
from .strict_models import ChannelReleasesModel as StrictModel

if TYPE_CHECKING:
    from .strict_models import (
        ChannelReleasesModel,
        Entry,
        FieldVersion,
        Thumbnail,
    )
else:
    from .optional_models import (
        ChannelReleasesModel,
        Entry,
        FieldVersion,
        Thumbnail,
    )

__all__ = [
    "ChannelReleasesModel",
    "Entry",
    "FieldVersion",
    "Thumbnail",
    "model_validate_json",
]


def model_validate_json(data: str | bytes | object, log_id: str) -> ChannelReleasesModel:
    """Read a downloaded file into ChannelReleasesModel."""
    return load.model_validate_json(StrictModel, OptionalModel, data, log_id)
