from typing import Annotated

from fastapi import APIRouter, Depends, File, Query, Request, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.limiter import limiter
from app.schemas.document import (
    DocumentListResponse,
    DocumentResultResponse,
    JobResponse,
)
from app.services.document_service import DocumentService

router = APIRouter()


@router.post("/process", response_model=JobResponse)
@limiter.limit("20/minute")
async def process_documents(
    request: Request,
    files: Annotated[list[UploadFile], File(...)],
    db: Session = Depends(get_db),
) -> JobResponse:
    service = DocumentService(db)
    return await service.process_documents(files)


@router.get("", response_model=DocumentListResponse)
def list_documents(
    db: Session = Depends(get_db),
    search: str | None = Query(default=None, max_length=120),
    status: str | None = Query(default=None, max_length=32),
) -> DocumentListResponse:
    service = DocumentService(db)
    return service.list_documents(search=search, status=status)


@router.get("/{document_id}/result", response_model=DocumentResultResponse)
def get_document_result(document_id: str, db: Session = Depends(get_db)) -> DocumentResultResponse:
    service = DocumentService(db)
    return service.get_document_result(document_id)

