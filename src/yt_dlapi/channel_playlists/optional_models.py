from typing import Self
from pydantic import ModelWrapValidatorHandler, PrivateAttr, model_validator
from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class Thumbnail(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    url: str | None = None
    height: int | None = None
    width: int | None = None
    preference: int | None = None
    id: str | None = None
    resolution: str | None = None

class Thumbnail1(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    url: str | None = None
    height: int | None = None
    width: int | None = None

class Entry(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    title: str | None = None
    thumbnails: list[Thumbnail1] | None = None
    duration: Any | None = None
    timestamp: Any | None = None
    ie_key: str | None = None
    id: str | None = None
    field_type: str | None = Field(None, alias='_type')
    url: str | None = None
    field__x_forwarded_for_ip: Any | None = Field(None, alias='__x_forwarded_for_ip')

class FieldVersion(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    version: str | None = None
    current_git_head: Any | None = None
    release_git_head: str | None = None
    repository: str | None = None

class ChannelPlaylistsModel(BaseModel):
    model_config = ConfigDict(extra='ignore', defer_build=True)
    id: str | None = None
    channel: str | None = None
    channel_id: str | None = None
    title: str | None = None
    availability: Any | None = None
    channel_follower_count: int | None = None
    description: str | None = None
    tags: list[str] | None = None
    thumbnails: list[Thumbnail] | None = None
    uploader_id: str | None = None
    uploader_url: str | None = None
    modified_date: Any | None = None
    view_count: Any | None = None
    playlist_count: int | None = None
    uploader: str | None = None
    channel_url: str | None = None
    field_type: str | None = Field(None, alias='_type')
    entries: list[Entry] | None = None
    extractor_key: str | None = None
    extractor: str | None = None
    webpage_url: str | None = None
    original_url: str | None = None
    webpage_url_basename: str | None = None
    webpage_url_domain: str | None = None
    release_year: Any | None = None
    epoch: int | None = None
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
