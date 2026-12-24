# TODO: Validate
"""Contains the YTDLAPI class."""

from __future__ import annotations

import json
from logging import NullHandler, getLogger
from time import monotonic

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

from yt_dlapi.channel import Channel
from yt_dlapi.channel_playlists import ChannelPlaylists
from yt_dlapi.channel_releases import ChannelReleases
from yt_dlapi.exceptions import (
    ExtractionError,
    NoContentError,
    ResourceNotFoundError,
)
from yt_dlapi.playlist import Playlist
from yt_dlapi.playlist_videos import PlaylistVideos
from yt_dlapi.video import Video

logger = getLogger(__name__)
logger.addHandler(NullHandler())


# TODO: Validate
class YTDLAPI:
    """YouTube API wrapper, built on yt-dlp."""

    # TODO: Validate
    def __init__(
        self,
        *,
        proxy: str | None = None,
        skip_player_js: bool = False,
    ) -> None:
        """Initializes the YTDLAPI client.

        The client holds one attribute per endpoint, so `client.video(id)` looks
        a video up and `client.video.download(id)` and `client.video.load(data)`
        are the halves of it.
        """
        # yt-dlp sends every request through this proxy URL when one is given.
        self.proxy = proxy
        # The YouTube player JavaScript is about 3 MB, or about 1 MB compressed.
        # yt-dlp only needs it to read the URLs of a video's formats, so a client
        # that does not use the formats can skip it.
        self.skip_player_js = skip_player_js
        self.channel = Channel(self)
        self.channel_playlists = ChannelPlaylists(self)
        self.channel_releases = ChannelReleases(self)
        self.playlist = Playlist(self)
        self.playlist_videos = PlaylistVideos(self)
        self.video = Video(self)

    # TODO: Validate
    def download(
        self,
        url: str,
        log_id: str,
        *,
        process: bool = False,
        extract_flat: bool = False,
    ) -> str:
        """Extracts a URL with yt-dlp and returns the JSON it answered with.

        Args:
            url: The page to extract.
            log_id: What this download is named by in the log.
            process: Whether child information is resolved into real values
                instead of being left as generators.
            extract_flat: Whether a listing page gives only the basics about
                each of its children instead of downloading each of them in
                full.

        Returns:
            The extracted information as JSON text, sanitized the way yt-dlp
            sanitizes it for `--dump-json`.

        Raises:
            ResourceNotFoundError: If YouTube has nothing under the URL.
            ExtractionError: If yt-dlp failed for any other reason.
            NoContentError: If yt-dlp extracted nothing at all from the URL.
        """
        logger.debug("Downloading: %s", log_id)
        start = monotonic()
        try:
            # YoutubeDL edits the options it is given, so it gets a fresh dict.
            ytdl_options: dict[str, object] = {"extract_flat": extract_flat}
            if self.proxy is not None:
                ytdl_options["proxy"] = self.proxy
            if self.skip_player_js:
                ytdl_options["extractor_args"] = {"youtube": {"player_skip": ["js"]}}
            with YoutubeDL(ytdl_options) as ytdl:
                extracted = ytdl.extract_info(url, download=False, process=process)
                sanitized = ytdl.sanitize_info(extracted)
        except DownloadError as err:
            message = str(err)
            missing = ("does not exist", "unavailable", "not found")
            if any(marker in message for marker in missing):
                raise ResourceNotFoundError(url, message) from err
            raise ExtractionError(url, message) from err

        if sanitized is None:
            raise NoContentError(url)

        logger.debug("Downloaded %s (%.4f s)", log_id, monotonic() - start)
        return json.dumps(sanitized)
