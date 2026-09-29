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

MODEL_NAME = "VideoModel"


# TODO: Validate
class VideoId(RecordingId[YTDLAPI]):
    video_id: str

    # TODO: Validate
    def download(self, client: YTDLAPI) -> str:
        return client.video.download(self.video_id)


VIDEO_IDS = load_ids(GENERATOR_PATHS, MODEL_NAME, VideoId)


# TODO: Validate
def generate_video(client: YTDLAPI) -> None:
    download_missing(GENERATOR_PATHS, MODEL_NAME, VIDEO_IDS, client)
    rebuild_model(GENERATOR_PATHS, MODEL_NAME, VideoId)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    generate_video(YTDLAPI())
