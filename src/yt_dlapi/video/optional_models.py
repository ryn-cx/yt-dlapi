from typing import Self
from pydantic import ModelWrapValidatorHandler, PrivateAttr, model_validator
from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class DownloaderOptions(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    http_chunk_size: int | None = None

class Format(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    asr: int | None = None
    filesize: Any | None = None
    format_id: str | None = None
    format_note: str | None = None
    source_preference: int | None = None
    fps: int | None = None
    audio_channels: int | None = None
    height: int | None = None
    quality: float | None = None
    has_drm: bool | None = None
    tbr: float | None = None
    filesize_approx: int | None = None
    width: int | None = None
    language: Any | None = None
    language_preference: int | None = None
    preference: Any | None = None
    ext: str | None = None
    vcodec: str | None = None
    acodec: str | None = None
    dynamic_range: Any | None = None
    url: str | None = None
    available_at: int | None = None
    downloader_options: DownloaderOptions | None = None

class Thumbnail(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    url: str | None = None
    height: int | None = None
    width: int | None = None
    preference: int | None = None

class EnItem(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    ext: str | None = None
    url: str | None = None
    name: str | None = None
    impersonate: bool | None = None
    field__yt_dlp_client: str | None = Field(None, alias='__yt_dlp_client')

class DeItem(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    ext: str | None = None
    url: str | None = None
    name: str | None = None
    impersonate: bool | None = None
    field__yt_dlp_client: str | None = Field(None, alias='__yt_dlp_client')

class Subtitles(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    en: list[EnItem] | None = None
    de: list[DeItem] | None = None

class Chapter(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    start_time: float | None = None
    title: str | None = None

class HeatmapItem(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    start_time: float | None = None
    end_time: float | None = None
    value: float | None = None

class FieldVersion(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    version: str | None = None
    current_git_head: Any | None = None
    release_git_head: str | None = None
    repository: str | None = None

class VideoModel(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    id: str | None = None
    title: str | None = None
    formats: list[Format] | None = None
    thumbnails: list[Thumbnail] | None = None
    thumbnail: str | None = None
    description: str | None = None
    channel_id: str | None = None
    channel_url: str | None = None
    duration: int | None = None
    view_count: int | None = None
    average_rating: Any | None = None
    age_limit: int | None = None
    webpage_url: str | None = None
    categories: list[str] | None = None
    tags: list[str] | None = None
    playable_in_embed: bool | None = None
    live_status: str | None = None
    media_type: str | None = None
    release_timestamp: Any | None = None
    field_format_sort_fields: list[str] | None = Field(None, alias='_format_sort_fields')
    automatic_captions: dict[str, Any] | None = None
    subtitles: Subtitles | None = None
    comment_count: int | None = None
    chapters: list[Chapter] | None = None
    heatmap: list[HeatmapItem] | None = None
    location: str | None = None
    like_count: int | None = None
    channel: str | None = None
    channel_follower_count: int | None = None
    creators: Any | None = None
    channel_is_verified: bool | None = None
    uploader: str | None = None
    uploader_id: str | None = None
    uploader_url: str | None = None
    upload_date: str | None = None
    timestamp: int | None = None
    availability: str | None = None
    field__post_extractor: Any | None = Field(None, alias='__post_extractor')
    original_url: str | None = None
    webpage_url_basename: str | None = None
    webpage_url_domain: str | None = None
    extractor: str | None = None
    extractor_key: str | None = None
    epoch: int | None = None
    field_type: str | None = Field(None, alias='_type')
    field_version: FieldVersion | None = Field(None, alias='_version')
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
