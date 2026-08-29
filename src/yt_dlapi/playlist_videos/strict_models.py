from typing import Self
from pydantic import ModelWrapValidatorHandler, PrivateAttr, model_validator
from pydantic import ConfigDict
from pydantic import BaseModel, Field
from typing import Any

class Thumbnail(BaseModel):
    model_config = ConfigDict(defer_build=True)
    url: str
    height: int
    width: int
    id: str
    resolution: str

class Thumbnail1(BaseModel):
    model_config = ConfigDict(defer_build=True)
    url: str
    height: int
    width: int

class Entry(BaseModel):
    model_config = ConfigDict(defer_build=True)
    title: str
    thumbnails: list[Thumbnail1]
    duration: float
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

class PlaylistVideosModel(BaseModel):
    model_config = ConfigDict(defer_build=True)
    id: str
    title: str
    availability: None
    channel_follower_count: None
    description: str
    tags: list[None]
    thumbnails: list[Thumbnail]
    modified_date: str
    view_count: int
    playlist_count: int
    channel: str
    channel_id: str
    uploader_id: str
    uploader: str
    channel_url: str
    uploader_url: str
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
