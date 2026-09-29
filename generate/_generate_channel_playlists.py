from __future__ import annotations

import logging

from good_ass_pydantic_integrator.recordings import (
    RecordingId,
    download_missing,
    load_ids,
    rebuild_model,
)

from generate.constants import GENERATOR_PATHS
from yt_dlapi import YTDLAPI

MODEL_NAME = "ChannelPlaylistsModel"


# TODO: Validate
class ChannelPlaylistsId(RecordingId[YTDLAPI]):
    channel: str

    # TODO: Validate
    def download(self, client: YTDLAPI) -> str:
        return client.channel_playlists.download(self.channel)


CHANNELS = load_ids(GENERATOR_PATHS, MODEL_NAME, ChannelPlaylistsId)


# TODO: Validate
def generate_channel_playlists(client: YTDLAPI) -> None:
    download_missing(GENERATOR_PATHS, MODEL_NAME, CHANNELS, client)
    rebuild_model(GENERATOR_PATHS, MODEL_NAME, ChannelPlaylistsId)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_channel_playlists(YTDLAPI())
