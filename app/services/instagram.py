
from urllib.parse import urlparse


ALLOWED_HOSTS = {
    "instagram.com",
    "www.instagram.com",
    "m.instagram.com"
}


def validate_instagram_url(raw_url: str) -> str:
    url = (raw_url or "").strip()

    if not url:
        raise ValueError("Please paste an Instagram link.")

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        raise ValueError("Invalid URL protocol.")

    hostname = (parsed.hostname or "").lower()

    if hostname not in ALLOWED_HOSTS:
        raise ValueError("Only Instagram links are supported.")

    if not parsed.path or parsed.path == "/":
        raise ValueError("Please provide a specific Instagram media or profile link.")

    return url
  
