from pathlib import Path

from fastapi import UploadFile
from slugify import slugify

from app.core.config import get_settings
from app.schemas.pipeline import UploadedAsset
from app.services.storage.base import StorageService


class LocalStorageService(StorageService):
    def __init__(self) -> None:
        self.settings = get_settings()
        self.root = Path(self.settings.storage_root)
        self.root.mkdir(parents=True, exist_ok=True)

    async def save_upload(self, file: UploadFile) -> UploadedAsset:
        safe_name = slugify(Path(file.filename or "document").stem) or "document"
        suffix = Path(file.filename or "").suffix.lower() or ".bin"
        destination = self.root / f"{safe_name}{suffix}"
        counter = 1
        while destination.exists():
            destination = self.root / f"{safe_name}-{counter}{suffix}"
            counter += 1

        content = await file.read()
        destination.write_bytes(content)
        return UploadedAsset(
            filename=file.filename or destination.name,
            storage_path=str(destination),
            mime_type=file.content_type or "application/octet-stream",
            size_bytes=len(content),
        )

