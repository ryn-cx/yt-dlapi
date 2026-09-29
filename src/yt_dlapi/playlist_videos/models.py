# ruff: noqa: D100
from typing import TYPE_CHECKING

from good_ass_pydantic_integrator import load

from .optional_models import PlaylistVideosModel as OptionalModel
from .strict_models import PlaylistVideosModel as StrictModel

if TYPE_CHECKING:
    from .strict_models import (
        Entry,
        FieldVersion,
        PlaylistVideosModel,
        Thumbnail,
        Thumbnail1,
    )
else:
    from .optional_models import (
        Entry,
        FieldVersion,
        PlaylistVideosModel,
        Thumbnail,
        Thumbnail1,
    )

__all__ = [
    "Entry",
    "FieldVersion",
    "PlaylistVideosModel",
    "Thumbnail",
    "Thumbnail1",
    "model_validate_json",
]


def model_validate_json(data: str | bytes | object, log_id: str) -> PlaylistVideosModel:
    """Read a downloaded file into PlaylistVideosModel."""
    return load.model_validate_json(StrictModel, OptionalModel, data, log_id)
