from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.document import Document
from app.models.processing_job import ProcessingJob
from app.repositories.document_repository import DocumentRepository
from app.schemas.document import DocumentListItem, DocumentListResponse, DocumentResultResponse, JobResponse
from app.services.jobs.pipeline import OCRPipeline
from app.services.storage.local import LocalStorageService

ALLOWED_MIME_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/jpg",
}


class DocumentService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.repository = DocumentRepository(db)
        self.storage = LocalStorageService()
        self.pipeline = OCRPipeline(self.repository)

    async def process_documents(self, files: list[UploadFile]) -> JobResponse:
        if not files:
            raise HTTPException(status_code=400, detail="At least one file is required.")

        document_ids: list[str] = []
        first_job_id = ""
        for file in files:
            self._validate_upload(file)
            stored = await self.storage.save_upload(file)
            document = self.repository.add_document(
                Document(
                    filename=stored.filename,
                    storage_path=stored.storage_path,
                    mime_type=stored.mime_type,
                    size_bytes=stored.size_bytes,
                    status="processing",
                )
            )
            job = self.repository.add_job(ProcessingJob(document_id=document.id, status="processing"))
            document_ids.append(document.id)
            if not first_job_id:
                first_job_id = job.id
            try:
                await self.pipeline.run(document, job)
            except ValueError as exc:
                document.status = "failed"
                job.status = "failed"
                job.error_message = str(exc)
                self.db.commit()
                raise HTTPException(status_code=422, detail=str(exc)) from exc
            except Exception as exc:
                document.status = "failed"
                job.status = "failed"
                job.error_message = "Unexpected processing error."
                self.db.commit()
                raise HTTPException(
                    status_code=500,
                    detail="The document upload succeeded, but processing failed on the server.",
                ) from exc

        self.db.commit()
        return JobResponse(job_id=first_job_id, status="processing", document_ids=document_ids)

    def list_documents(self, search: str | None = None, status: str | None = None) -> DocumentListResponse:
        documents = self.repository.list_documents(search=search, status=status)
        items = [
            DocumentListItem(
                id=document.id,
                filename=document.filename,
                status=document.status,
                document_type=document.document_type,
                created_at=document.created_at,
                updated_at=document.updated_at,
            )
            for document in documents
        ]
        return DocumentListResponse(items=items)

    def get_document_result(self, document_id: str) -> DocumentResultResponse:
        document = self.repository.get_document(document_id)
        if not document:
            raise HTTPException(status_code=404, detail="Document not found.")
        ocr_result = document.ocr_result
        extracted = document.extracted_entity
        return DocumentResultResponse(
            id=document.id,
            filename=document.filename,
            status=document.status,
            document_type=document.document_type,
            raw_text=ocr_result.raw_text if ocr_result else "",
            data=extracted.data_json if extracted else {},
            confidence=extracted.confidence_json if extracted else {},
            pages=ocr_result.pages_json if ocr_result else [],
            bounding_boxes=ocr_result.bounding_boxes_json if ocr_result else [],
            highlights=extracted.highlights_json if extracted else {},
        )

    def _validate_upload(self, file: UploadFile) -> None:
        if (file.content_type or "") not in ALLOWED_MIME_TYPES:
            raise HTTPException(status_code=400, detail="Unsupported file type.")
        if not file.filename:
            raise HTTPException(status_code=400, detail="Filename is required.")
        max_size = self.settings.max_upload_size_mb * 1024 * 1024
        declared_size = getattr(file, "size", None)
        if declared_size and declared_size > max_size:
            raise HTTPException(status_code=400, detail="File exceeds maximum allowed size.")
