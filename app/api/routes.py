
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.instagram import validate_instagram_url
from app.services.media import inspect_media, download_media

router = APIRouter(prefix="/api")


class AnalyzeRequest(BaseModel):
    url: str


class DownloadRequest(BaseModel):
    url: str
    format_id: str | None = None


@router.post("/analyze")
def analyze_media(payload: AnalyzeRequest):
    try:
        url = validate_instagram_url(payload.url)
        return inspect_media(url)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Media unavailable. It may be private, restricted, deleted or unsupported."
        )


@router.post("/download")
def download_instagram_media(payload: DownloadRequest):
    try:
        url = validate_instagram_url(payload.url)
        file_path = download_media(url, payload.format_id)

        from fastapi.responses import FileResponse

        return FileResponse(
            path=str(file_path),
            filename=file_path.name,
            media_type="application/octet-stream"
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Unable to download this media."
  )
      
