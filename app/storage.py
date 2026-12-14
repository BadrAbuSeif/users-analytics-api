"""Saving and deleting uploaded images."""

import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile, status

UPLOAD_DIR = Path("uploads")
MAX_SIZE = 5 * 1024 * 1024  # 5 MB

# The extension comes from this table, never from the client's filename,
# so nobody can upload something like "page.html" and have it served back.
EXTENSIONS = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
}


def save_image(file: UploadFile) -> str:
    """Store the image and return the URL it is served from."""
    extension = EXTENSIONS.get(file.content_type)
    if extension is None:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Only JPG, PNG, WEBP or GIF images are allowed")

    # Read one byte past the limit to know whether the file is too big.
    data = file.file.read(MAX_SIZE + 1)
    if len(data) > MAX_SIZE:
        raise HTTPException(413, "Image must be 5 MB or smaller")

    UPLOAD_DIR.mkdir(exist_ok=True)
    filename = f"{uuid.uuid4().hex}{extension}"
    (UPLOAD_DIR / filename).write_bytes(data)
    return f"/uploads/{filename}"


def delete_image(url: str | None) -> None:
    if url:
        # Keep only the file name so we never delete outside the uploads folder.
        (UPLOAD_DIR / Path(url).name).unlink(missing_ok=True)
