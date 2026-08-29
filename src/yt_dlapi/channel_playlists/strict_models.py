from typing import Any, Self
from pydantic import ModelWrapValidatorHandler, PrivateAttr, model_validator
from pydantic import ConfigDict
from pydantic import BaseModel, Field

class Thumbnail(BaseModel):
    model_config = ConfigDict(defer_build=True)
    url: str
    height: int | None = None
    width: int | None = None
    preference: int | None = None
    id: str
    resolution: str | None = None

class Thumbnail1(BaseModel):
    model_config = ConfigDict(defer_build=True)
    url: str
    height: int
    width: int

class Entry(BaseModel):
    model_config = ConfigDict(defer_build=True)
    title: str
    thumbnails: list[Thumbnail1]
    duration: None
    timestamp: None
    ie_key: str
    id: str
    field_type: str = Field(..., alias='_type')
    url: str
    field__x_forwarded_for_ip: None = Field(..., alias='__x_forwarded_for_ip')

class FieldVersion(BaseModel):
    model_config = ConfigDict(defer_build=True)
    version: str
    current_git_head: None
    release_git_head: str
    repository: str

class ChannelPlaylistsModel(BaseModel):
    model_config = ConfigDict(defer_build=True)
    id: str
    channel: str
    channel_id: str
    title: str
    availability: None
    channel_follower_count: int
    description: str
    tags: list[str]
    thumbnails: list[Thumbnail]
    uploader_id: str
    uploader_url: str
    modified_date: None
    view_count: None
    playlist_count: int
    uploader: str
    channel_url: str
    field_type: str = Field(..., alias='_type')
    entries: list[Entry]
    extractor_key: str
    extractor: str
    webpage_url: str
    original_url: str
    webpage_url_basename: str
    webpage_url_domain: str
    release_year: None
    epoch: int
    field_version: FieldVersion = Field(..., alias='_version')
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
