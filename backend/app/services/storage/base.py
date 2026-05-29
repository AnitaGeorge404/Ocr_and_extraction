from abc import ABC, abstractmethod

from fastapi import UploadFile

from app.schemas.pipeline import UploadedAsset


class StorageService(ABC):
    @abstractmethod
    async def save_upload(self, file: UploadFile) -> UploadedAsset:
        raise NotImplementedError

