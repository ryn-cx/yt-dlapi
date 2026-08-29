# TODO: Validate
import pytest

from yt_dlapi import YTDLAPI


# TODO: Validate
@pytest.fixture(scope="session")
def client() -> YTDLAPI:
    return YTDLAPI()
