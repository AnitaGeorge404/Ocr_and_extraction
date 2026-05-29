from collections.abc import Generator

from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.services.document_service import DocumentService


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_document_service(db: Session) -> DocumentService:
    return DocumentService(db=db)

