
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = Path(
    os.getenv("INSTAPRO_DATA_DIR", BASE_DIR / "data")
)

DOWNLOAD_DIR = DATA_DIR / "downloads"

DATABASE_PATH = DATA_DIR / "instapro.db"

MAX_DOWNLOAD_MB = int(
    os.getenv("MAX_DOWNLOAD_MB", "200")
)

DOWNLOAD_TTL_HOURS = int(
    os.getenv("DOWNLOAD_TTL_HOURS", "2")
)

APP_NAME = "InstaPro"

APP_VERSION = "1.0.0"
