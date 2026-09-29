# ruff: noqa: D100
from typing import TYPE_CHECKING

from good_ass_pydantic_integrator import load

from .optional_models import ChannelModel as OptionalModel
from .strict_models import ChannelModel as StrictModel

if TYPE_CHECKING:
    from .strict_models import (
        ChannelModel,
        FieldVersion,
        Thumbnail,
    )
else:
    from .optional_models import (
        ChannelModel,
        FieldVersion,
        Thumbnail,
    )

__all__ = [
    "ChannelModel",
    "FieldVersion",
    "Thumbnail",
    "model_validate_json",
]


def model_validate_json(data: str | bytes | object, log_id: str) -> ChannelModel:
    """Read a downloaded file into ChannelModel."""
    return load.model_validate_json(StrictModel, OptionalModel, data, log_id)
