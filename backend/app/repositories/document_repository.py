from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.extracted_entity import ExtractedEntity
from app.models.ocr_result import OCRResult
from app.models.processing_job import ProcessingJob


class DocumentRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def add_document(self, document: Document) -> Document:
        self.db.add(document)
        self.db.flush()
        return document

    def add_job(self, job: ProcessingJob) -> ProcessingJob:
        self.db.add(job)
        self.db.flush()
        return job

    def upsert_ocr_result(self, record: OCRResult) -> OCRResult:
        self.db.add(record)
        self.db.flush()
        return record

    def upsert_extracted_entity(self, entity: ExtractedEntity) -> ExtractedEntity:
        self.db.add(entity)
        self.db.flush()
        return entity

    def get_document(self, document_id: str) -> Document | None:
        return self.db.scalar(select(Document).where(Document.id == document_id))

    def get_document_with_relations(self, document_id: str) -> Document | None:
        stmt = (
            select(Document)
            .where(Document.id == document_id)
            .options()
        )
        return self.db.scalar(stmt)

    def list_documents(self, search: str | None, status: str | None) -> list[Document]:
        stmt = select(Document).order_by(Document.created_at.desc())
        if search:
            stmt = stmt.where(Document.search_vector.ilike(f"%{search}%"))
        if status:
            stmt = stmt.where(Document.status == status)
        return list(self.db.scalars(stmt))

