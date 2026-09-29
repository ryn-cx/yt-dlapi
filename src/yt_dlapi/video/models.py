# ruff: noqa: D100
from typing import TYPE_CHECKING

from good_ass_pydantic_integrator import load

from .optional_models import VideoModel as OptionalModel
from .strict_models import VideoModel as StrictModel

if TYPE_CHECKING:
    from .strict_models import (
        Chapter,
        DeItem,
        DownloaderOptions,
        EnItem,
        FieldVersion,
        Format,
        HeatmapItem,
        Subtitles,
        Thumbnail,
        VideoModel,
    )
else:
    from .optional_models import (
        Chapter,
        DeItem,
        DownloaderOptions,
        EnItem,
        FieldVersion,
        Format,
        HeatmapItem,
        Subtitles,
        Thumbnail,
        VideoModel,
    )

__all__ = [
    "Chapter",
    "DeItem",
    "DownloaderOptions",
    "EnItem",
    "FieldVersion",
    "Format",
    "HeatmapItem",
    "Subtitles",
    "Thumbnail",
    "VideoModel",
    "model_validate_json",
]


def model_validate_json(data: str | bytes | object, log_id: str) -> VideoModel:
    """Read a downloaded file into VideoModel."""
    return load.model_validate_json(StrictModel, OptionalModel, data, log_id)
