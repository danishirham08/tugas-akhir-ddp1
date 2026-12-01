import asyncio
import base64
from datetime import datetime, timezone
from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSessionManager as MediaManager,
    GlobalSystemMediaTransportControlsSessionPlaybackStatus as PlaybackStatus,
)
from winrt.windows.storage.streams import Buffer, DataReader, InputStreamOptions


async def _fetch_media_info():
    sessions = await MediaManager.request_async()
    session = sessions.get_current_session()
    if not session:
        return {"active": False}

    info = await session.try_get_media_properties_async()
    playback = session.get_playback_info()
    is_playing = (
        playback.playback_status == PlaybackStatus.PLAYING
        if playback else False
    )

    # Ambil posisi detik berjalan & total durasi lagu
    position_sec = 0
    duration_sec = 0
    try:
        timeline = session.get_timeline_properties()
        if timeline and timeline.end_time:
            duration_sec = max(0, int(timeline.end_time.total_seconds()))
            pos = timeline.position.total_seconds()
            if is_playing and timeline.last_updated_time:
                elapsed = (datetime.now(timezone.utc) - timeline.last_updated_time).total_seconds()
                if elapsed > 0:
                    pos += elapsed
            position_sec = max(0, min(int(pos), duration_sec))
    except Exception:
        position_sec = 0
        duration_sec = 0

    # Konversi thumbnail cover album ke base64
    thumbnail_b64 = ""
    if info.thumbnail:
        try:
            stream = await info.thumbnail.open_read_async()
            size = stream.size
            if size > 0:
                buf = Buffer(size)
                await stream.read_async(buf, size, InputStreamOptions.READ_AHEAD)
                reader = DataReader.from_buffer(buf)
                raw_bytes = bytearray(size)
                reader.read_bytes(raw_bytes)
                b64 = base64.b64encode(bytes(raw_bytes)).decode("utf-8")
                thumbnail_b64 = f"data:image/jpeg;base64,{b64}"
        except Exception:
            thumbnail_b64 = ""

    return {
        "active": True,
        "title": info.title or "Tanpa Judul",
        "artist": info.artist or "Artis Tidak Diketahui",
        "is_playing": is_playing,
        "thumbnail": thumbnail_b64,
        "position": position_sec,
        "duration": duration_sec,
    }

async def _send_media_command(action):
    sessions = await MediaManager.request_async()
    session = sessions.get_current_session()
    if not session:
        return False

    if action == "toggle":
        return await session.try_toggle_play_pause_async()
    elif action == "next":
        return await session.try_skip_next_async()
    elif action == "prev":
        return await session.try_skip_previous_async()
    return False


def get_now_playing():
    try:
        return asyncio.run(_fetch_media_info())
    except Exception:
        return {"active": False}


def control_media(action):
    try:
        return asyncio.run(_send_media_command(action))
    except Exception:
        return False