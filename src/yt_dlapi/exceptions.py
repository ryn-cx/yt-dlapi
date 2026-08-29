# TODO: Validate
"""Exceptions."""

from __future__ import annotations


# TODO: Validate
class YTDLAPIError(Exception):
    """Base exception for yt-dlapi."""

    response: str | None = None


# TODO: Validate
class ExtractionError(YTDLAPIError):
    """Raised when yt-dlp fails to extract a URL."""

    # TODO: Validate
    def __init__(self, url: str, response: str | None) -> None:
        """Initialize with the URL and what yt-dlp said about it."""
        self.url = url
        self.response = response
        super().__init__(f"Could not extract {url}")


# TODO: Validate
class NoContentError(ExtractionError):
    """Raised when yt-dlp extracts nothing at all from a URL."""

    # TODO: Validate
    def __init__(self, url: str) -> None:
        """Initialize with the URL that gave nothing."""
        super().__init__(url, None)


# TODO: Validate
class ResourceNotFoundError(ExtractionError):
    """Raised when yt-dlp reports that the requested resource does not exist."""


# TODO: Validate
class VideoNotFoundError(ResourceNotFoundError):
    """Raised when the requested video does not exist."""

    # TODO: Validate
    def __init__(self, video_id: str, url: str, response: str | None) -> None:
        """Initialize with the video id and what yt-dlp said about it."""
        self.video_id = video_id
        super().__init__(url, response)


# TODO: Validate
class ChannelNotFoundError(ResourceNotFoundError):
    """Raised when the requested channel does not exist."""

    # TODO: Validate
    def __init__(self, channel: str, url: str, response: str | None) -> None:
        """Initialize with the channel id or handle and what yt-dlp said about it."""
        self.channel = channel
        super().__init__(url, response)


# TODO: Validate
class PlaylistNotFoundError(ResourceNotFoundError):
    """Raised when the requested playlist does not exist."""

    # TODO: Validate
    def __init__(self, playlist_id: str, url: str, response: str | None) -> None:
        """Initialize with the playlist id and what yt-dlp said about it."""
        self.playlist_id = playlist_id
        super().__init__(url, response)


# TODO: Validate
class InvalidFileError(YTDLAPIError):
    """Raised when a downloaded file is not for what was requested."""

    # TODO: Validate
    def __init__(self, field: str, expected: object, response: str) -> None:
        """Initialize with the field that did not match and the download."""
        self.field = field
        self.expected = expected
        self.response = response
        super().__init__(f"Downloaded file is not for {field} {expected!r}")
