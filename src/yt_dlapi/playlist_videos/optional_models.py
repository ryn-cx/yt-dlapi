from typing import Self
from pydantic import ModelWrapValidatorHandler, PrivateAttr, model_validator
from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class Thumbnail(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    url: str | Any = Field(default=None, union_mode='left_to_right')
    height: int | Any = Field(default=None, union_mode='left_to_right')
    width: int | Any = Field(default=None, union_mode='left_to_right')
    id: str | Any = Field(default=None, union_mode='left_to_right')
    resolution: str | Any = Field(default=None, union_mode='left_to_right')

class Thumbnail1(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    url: str | Any = Field(default=None, union_mode='left_to_right')
    height: int | Any = Field(default=None, union_mode='left_to_right')
    width: int | Any = Field(default=None, union_mode='left_to_right')

class Entry(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    title: str | Any = Field(default=None, union_mode='left_to_right')
    thumbnails: list[Thumbnail1] | Any = Field(default=None, union_mode='left_to_right')
    duration: float | Any = Field(default=None, union_mode='left_to_right')
    timestamp: Any | None = None
    ie_key: str | Any = Field(default=None, union_mode='left_to_right')
    id: str | Any = Field(default=None, union_mode='left_to_right')
    field_type: str | Any = Field(None, alias='_type', union_mode='left_to_right')
    url: str | Any = Field(default=None, union_mode='left_to_right')
    field__x_forwarded_for_ip: Any | None = Field(None, alias='__x_forwarded_for_ip')

class FieldVersion(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    version: str | Any = Field(default=None, union_mode='left_to_right')
    current_git_head: Any | None = None
    release_git_head: str | Any = Field(default=None, union_mode='left_to_right')
    repository: str | Any = Field(default=None, union_mode='left_to_right')

class PlaylistVideosModel(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    id: str | Any = Field(default=None, union_mode='left_to_right')
    title: str | Any = Field(default=None, union_mode='left_to_right')
    availability: Any | None = None
    channel_follower_count: Any | None = None
    description: str | Any = Field(default=None, union_mode='left_to_right')
    tags: list[Any] | Any = Field(default=None, union_mode='left_to_right')
    thumbnails: list[Thumbnail] | Any = Field(default=None, union_mode='left_to_right')
    modified_date: str | Any = Field(default=None, union_mode='left_to_right')
    view_count: int | Any = Field(default=None, union_mode='left_to_right')
    playlist_count: int | Any = Field(default=None, union_mode='left_to_right')
    channel: str | Any = Field(default=None, union_mode='left_to_right')
    channel_id: str | Any = Field(default=None, union_mode='left_to_right')
    uploader_id: str | Any = Field(default=None, union_mode='left_to_right')
    uploader: str | Any = Field(default=None, union_mode='left_to_right')
    channel_url: str | Any = Field(default=None, union_mode='left_to_right')
    uploader_url: str | Any = Field(default=None, union_mode='left_to_right')
    field_type: str | Any = Field(None, alias='_type', union_mode='left_to_right')
    entries: list[Entry] | Any = Field(default=None, union_mode='left_to_right')
    extractor_key: str | Any = Field(default=None, union_mode='left_to_right')
    extractor: str | Any = Field(default=None, union_mode='left_to_right')
    webpage_url: str | Any = Field(default=None, union_mode='left_to_right')
    original_url: str | Any = Field(default=None, union_mode='left_to_right')
    webpage_url_basename: str | Any = Field(default=None, union_mode='left_to_right')
    webpage_url_domain: str | Any = Field(default=None, union_mode='left_to_right')
    release_year: Any | None = None
    epoch: int | Any = Field(default=None, union_mode='left_to_right')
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
