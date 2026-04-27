import re


def parse_track_id(url: str):
    match = re.search(r"album/(\d+)/track/(\d+)", url)
    if match:
        return match.group(1), match.group(2)
    return None, None


def ms_to_mmss(ms: int) -> str:
    total_sec = ms // 1000
    return f"{total_sec // 60}:{total_sec % 60:02d}"