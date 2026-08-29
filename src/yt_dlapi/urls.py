# TODO: Validate
"""The two names a channel goes by, and the URL each of them makes."""

from __future__ import annotations


# TODO: Validate
def is_channel_id(channel: str) -> bool:
    """Return whether `channel` is a channel id rather than a handle.

    A channel id is `UC` followed by 22 more characters.
    """
    channel_id_length = 24
    return channel.startswith("UC") and len(channel) == channel_id_length


# TODO: Validate
def channel_handle(channel: str) -> str:
    """Return `channel` written the way a response writes a handle."""
    return channel if channel.startswith("@") else f"@{channel}"


# TODO: Validate
def channel_url(channel: str, tab: str = "") -> str:
    """Return the URL of a channel, or of one tab of it.

    Args:
        channel: A channel id (`UC...`) or a handle, with or without its `@`.
        tab: The tab to link to, such as `playlists`, or `""` for the channel
            itself.
    """
    channel_path = (
        f"channel/{channel}" if is_channel_id(channel) else channel_handle(channel)
    )
    tab_path = f"/{tab}" if tab else ""
    return f"https://www.youtube.com/{channel_path}{tab_path}"
