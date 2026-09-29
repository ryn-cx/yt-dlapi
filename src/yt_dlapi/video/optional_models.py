from typing import Self
from pydantic import ModelWrapValidatorHandler, PrivateAttr, model_validator
from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class DownloaderOptions(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    http_chunk_size: int | Any = Field(default=None, union_mode='left_to_right')

class Format(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    asr: int | Any = Field(default=None, union_mode='left_to_right')
    filesize: Any | None = None
    format_id: str | Any = Field(default=None, union_mode='left_to_right')
    format_note: str | Any = Field(default=None, union_mode='left_to_right')
    source_preference: int | Any = Field(default=None, union_mode='left_to_right')
    fps: int | Any = Field(default=None, union_mode='left_to_right')
    audio_channels: int | Any = Field(default=None, union_mode='left_to_right')
    height: int | Any = Field(default=None, union_mode='left_to_right')
    quality: float | Any = Field(default=None, union_mode='left_to_right')
    has_drm: bool | Any = Field(default=None, union_mode='left_to_right')
    tbr: float | Any = Field(default=None, union_mode='left_to_right')
    filesize_approx: int | Any = Field(default=None, union_mode='left_to_right')
    width: int | Any = Field(default=None, union_mode='left_to_right')
    language: Any | None = None
    language_preference: int | Any = Field(default=None, union_mode='left_to_right')
    preference: Any | None = None
    ext: str | Any = Field(default=None, union_mode='left_to_right')
    vcodec: str | Any = Field(default=None, union_mode='left_to_right')
    acodec: str | Any = Field(default=None, union_mode='left_to_right')
    dynamic_range: Any | None = None
    url: str | Any = Field(default=None, union_mode='left_to_right')
    available_at: int | Any = Field(default=None, union_mode='left_to_right')
    downloader_options: DownloaderOptions | Any = Field(default=None, union_mode='left_to_right')

class Thumbnail(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    url: str | Any = Field(default=None, union_mode='left_to_right')
    height: int | Any = Field(default=None, union_mode='left_to_right')
    width: int | Any = Field(default=None, union_mode='left_to_right')
    preference: int | Any = Field(default=None, union_mode='left_to_right')

class EnItem(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    ext: str | Any = Field(default=None, union_mode='left_to_right')
    url: str | Any = Field(default=None, union_mode='left_to_right')
    name: str | Any = Field(default=None, union_mode='left_to_right')
    impersonate: bool | Any = Field(default=None, union_mode='left_to_right')
    field__yt_dlp_client: str | Any = Field(None, alias='__yt_dlp_client', union_mode='left_to_right')

class DeItem(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    ext: str | Any = Field(default=None, union_mode='left_to_right')
    url: str | Any = Field(default=None, union_mode='left_to_right')
    name: str | Any = Field(default=None, union_mode='left_to_right')
    impersonate: bool | Any = Field(default=None, union_mode='left_to_right')
    field__yt_dlp_client: str | Any = Field(None, alias='__yt_dlp_client', union_mode='left_to_right')

class Subtitles(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    en: list[EnItem] | Any = Field(default=None, union_mode='left_to_right')
    de: list[DeItem] | Any = Field(default=None, union_mode='left_to_right')

class Chapter(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    start_time: float | Any = Field(default=None, union_mode='left_to_right')
    title: str | Any = Field(default=None, union_mode='left_to_right')

class HeatmapItem(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    start_time: float | Any = Field(default=None, union_mode='left_to_right')
    end_time: float | Any = Field(default=None, union_mode='left_to_right')
    value: float | Any = Field(default=None, union_mode='left_to_right')

class FieldVersion(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    version: str | Any = Field(default=None, union_mode='left_to_right')
    current_git_head: Any | None = None
    release_git_head: str | Any = Field(default=None, union_mode='left_to_right')
    repository: str | Any = Field(default=None, union_mode='left_to_right')

class VideoModel(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    id: str | Any = Field(default=None, union_mode='left_to_right')
    title: str | Any = Field(default=None, union_mode='left_to_right')
    formats: list[Format] | Any = Field(default=None, union_mode='left_to_right')
    thumbnails: list[Thumbnail] | Any = Field(default=None, union_mode='left_to_right')
    thumbnail: str | Any = Field(default=None, union_mode='left_to_right')
    description: str | Any = Field(default=None, union_mode='left_to_right')
    channel_id: str | Any = Field(default=None, union_mode='left_to_right')
    channel_url: str | Any = Field(default=None, union_mode='left_to_right')
    duration: int | Any = Field(default=None, union_mode='left_to_right')
    view_count: int | Any = Field(default=None, union_mode='left_to_right')
    average_rating: Any | None = None
    age_limit: int | Any = Field(default=None, union_mode='left_to_right')
    webpage_url: str | Any = Field(default=None, union_mode='left_to_right')
    categories: list[str] | Any = Field(default=None, union_mode='left_to_right')
    tags: list[str] | Any = Field(default=None, union_mode='left_to_right')
    playable_in_embed: bool | Any = Field(default=None, union_mode='left_to_right')
    live_status: str | Any = Field(default=None, union_mode='left_to_right')
    media_type: str | Any = Field(default=None, union_mode='left_to_right')
    release_timestamp: Any | None = None
    field_format_sort_fields: list[str] | Any = Field(None, alias='_format_sort_fields', union_mode='left_to_right')
    automatic_captions: dict[str, Any] | Any = Field(default=None, union_mode='left_to_right')
    subtitles: Subtitles | Any = Field(default=None, union_mode='left_to_right')
    comment_count: int | Any = Field(default=None, union_mode='left_to_right')
    chapters: list[Chapter] | Any = Field(default=None, union_mode='left_to_right')
    heatmap: list[HeatmapItem] | Any = Field(default=None, union_mode='left_to_right')
    location: str | Any = Field(default=None, union_mode='left_to_right')
    like_count: int | Any = Field(default=None, union_mode='left_to_right')
    channel: str | Any = Field(default=None, union_mode='left_to_right')
    channel_follower_count: int | Any = Field(default=None, union_mode='left_to_right')
    creators: Any | None = None
    channel_is_verified: bool | Any = Field(default=None, union_mode='left_to_right')
    uploader: str | Any = Field(default=None, union_mode='left_to_right')
    uploader_id: str | Any = Field(default=None, union_mode='left_to_right')
    uploader_url: str | Any = Field(default=None, union_mode='left_to_right')
    upload_date: str | Any = Field(default=None, union_mode='left_to_right')
    timestamp: int | Any = Field(default=None, union_mode='left_to_right')
    availability: str | Any = Field(default=None, union_mode='left_to_right')
    field__post_extractor: Any | None = Field(None, alias='__post_extractor')
    original_url: str | Any = Field(default=None, union_mode='left_to_right')
    webpage_url_basename: str | Any = Field(default=None, union_mode='left_to_right')
    webpage_url_domain: str | Any = Field(default=None, union_mode='left_to_right')
    extractor: str | Any = Field(default=None, union_mode='left_to_right')
    extractor_key: str | Any = Field(default=None, union_mode='left_to_right')
    epoch: int | Any = Field(default=None, union_mode='left_to_right')
    field_type: str | Any = Field(None, alias='_type', union_mode='left_to_right')
    field_version: FieldVersion | Any = Field(None, alias='_version', union_mode='left_to_right')
    _raw_input: Any = PrivateAttr(default=None)

    @model_validator(mode='wrap')
    @classmethod
    def _capture_raw_input(cls, data: Any, handler: ModelWrapValidatorHandler[Self]) -> Self:
        """Validate the model and keep the input it was built from."""
        model = handler(data)
        model._raw_input = data
        return model

    @property
    def raw_input(self) -> Any:
        """The input this model was validated from, as it was handed over."""
        return self._raw_input
