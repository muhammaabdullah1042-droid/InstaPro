
import re
import uuid
from pathlib import Path

import yt_dlp

from app.config import DOWNLOAD_DIR, MAX_DOWNLOAD_MB


def inspect_media(url: str):
    options = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "noplaylist": True,
        "socket_timeout": 25,
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=False)

    if not info:
        raise RuntimeError("No media information found.")

    formats = []

    for item in info.get("formats", []):
        if not item.get("url"):
            continue

        formats.append({
            "format_id": str(item.get("format_id", "")),
            "ext": item.get("ext"),
            "height": item.get("height"),
            "filesize": (
                item.get("filesize")
                or item.get("filesize_approx")
            ),
            "has_audio": item.get("acodec") != "none",
            "has_video": item.get("vcodec") != "none",
        })

    return {
        "title": info.get("title") or "Instagram Media",
        "thumbnail": info.get("thumbnail"),
        "uploader": info.get("uploader"),
        "duration": info.get("duration"),
        "formats": formats,
    }


def download_media(url: str, format_id=None):
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    if format_id:
        if not re.fullmatch(r"[A-Za-z0-9+/_-]{1,80}", format_id):
            raise ValueError("Invalid format selection.")

    job_id = uuid.uuid4().hex

    output_template = str(
        DOWNLOAD_DIR / f"{job_id}.%(ext)s"
    )

    options = {
        "quiet": True,
        "no_warnings": True,
        "outtmpl": output_template,
        "noplaylist": True,
        "restrictfilenames": True,
        "max_filesize": MAX_DOWNLOAD_MB * 1024 * 1024,
        "socket_timeout": 30,
        "format": format_id or "best",
        "merge_output_format": "mp4",
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

    files = list(DOWNLOAD_DIR.glob(job_id + ".*"))

    files = [
        file for file in files
        if file.is_file()
        and file.suffix not in (".part", ".ytdl")
    ]

    if not files:
        raise RuntimeError("Download file was not created.")

    return files[0]
  
