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

MODEL_NAME = "PlaylistModel"


# TODO: Validate
class PlaylistId(RecordingId[YTDLAPI]):
    playlist_id: str

    # TODO: Validate
    def download(self, client: YTDLAPI) -> str:
        return client.playlist.download(self.playlist_id)


PLAYLIST_IDS = load_ids(GENERATOR_PATHS, MODEL_NAME, PlaylistId)


# TODO: Validate
def generate_playlist(client: YTDLAPI) -> None:
    download_missing(GENERATOR_PATHS, MODEL_NAME, PLAYLIST_IDS, client)
    rebuild_model(GENERATOR_PATHS, MODEL_NAME, PlaylistId)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_playlist(YTDLAPI())
