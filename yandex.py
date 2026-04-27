import os
import logging
from yandex_music import Client

from utils import parse_track_id, ms_to_mmss

logger = logging.getLogger(__name__)

YANDEX_TOKEN = os.environ.get("YANDEX_MUSIC_TOKEN", "")

try:
    ym_client = Client(YANDEX_TOKEN).init()
    logger.info("Yandex Music client initialized")
except Exception as e:
    ym_client = None
    logger.warning(f"Yandex Music init failed: {e}")


def get_track_info(url: str) -> str:
    if ym_client is None:
        return "❌ Нет подключения к Яндекс.Музыке. Проверьте YANDEX_MUSIC_TOKEN."

    album_id, track_id = parse_track_id(url)
    if not track_id:
        return "❌ Неверная ссылка на трек."

    try:
        tracks = ym_client.tracks([f"{track_id}:{album_id}"])
        if not tracks:
            return "❌ Трек не найден."

        track = tracks[0]

        title = track.title or "—"
        artists = ", ".join(a.name for a in track.artists) if track.artists else "—"
        duration = ms_to_mmss(track.duration_ms) if track.duration_ms else "—"

        cover_url = None
        if track.cover_uri:
            cover_url = "https://" + track.cover_uri.replace("%%", "400x400")

        result = (
            f"🎵 *{title}*\n"
            f"👤 Артист: {artists}\n"
            f"⏱ Длительность: {duration}"
        )

        if cover_url:
            result += f"\n\n🖼 {cover_url}"

        return result

    except Exception as e:
        logger.error(f"Error fetching track: {e}")
        return f"❌ Ошибка: {e}"