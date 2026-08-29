<!-- TODO: Validate -->
# yt-dlapi

Unofficial YouTube API built on [yt-dlp](https://github.com/yt-dlp/yt-dlp).

`yt-dlapi` hands yt-dlp a URL and reads the JSON it answers with into a model
generated from the responses recorded under `tests/_files`.

## Installation

```bash
uv add git+https://github.com/ryn-cx/yt-dlapi
```

## Usage

Each endpoint is called to download and read in one step, or asked for the two
halves separately with `download` and `load`.

```python
from yt_dlapi import YTDLAPI

client = YTDLAPI()

# A single video, by video id.
video = client.video("jNQXAC9IVRw")
print(video.title, video.view_count)

# The two halves of the same call.
downloaded = client.video.download("jNQXAC9IVRw")
video = client.video.load(downloaded)

# A channel, by its id or by its handle, with or without the `@`.
channel = client.channel("jawed")
channel = client.channel("UC4QobU6STFB0P71PMvOGN5A")

# A playlist, by playlist id. The videos on it are a separate download.
playlist = client.playlist("PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh")
videos = client.playlist_videos("PLuhl9TnQPDCnWIhy_KSbtFwXVQnNvgfSh")

# A channel's uploads are a playlist too, under a `UU...` id.
uploads = client.playlist_videos("UU4QobU6STFB0P71PMvOGN5A")

# The playlists a channel made, and the albums and singles it released.
playlists = client.channel_playlists("jawed")
releases = client.channel_releases("@kendricklamar")

for release in releases.entries:
    print(release.title, release.url)
```

## Models

`models.json`, `strict_models.py`, `optional_models.py` and `models.py` are
generated and are never edited by hand. Rebuild them from the recorded
responses with:

```bash
uv run python -m generate.generate_models
```
