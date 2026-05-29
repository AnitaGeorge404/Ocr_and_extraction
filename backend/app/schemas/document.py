from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class BoundingBoxSchema(BaseModel):
    text: str
    confidence: float
    polygon: list[list[float]]
    page: int


class OCRPageSchema(BaseModel):
    page_number: int
    width: int
    height: int
    text: str
    average_confidence: float


class OCRResultSchema(BaseModel):
    text: str
    bounding_boxes: list[BoundingBoxSchema]
    pages: list[OCRPageSchema]
    average_confidence: float


class ExtractedEntitySchema(BaseModel):
    schema_name: str
    data: dict[str, Any]
    confidence: dict[str, float]
    highlights: dict[str, Any]


class JobResponse(BaseModel):
    job_id: str
    status: str
    document_ids: list[str] = Field(default_factory=list)


class DocumentListItem(BaseModel):
    id: str
    filename: str
    status: str
    document_type: str | None = None
    created_at: datetime
    updated_at: datetime


class DocumentListResponse(BaseModel):
    items: list[DocumentListItem]


class DocumentResultResponse(BaseModel):
    id: str
    filename: str
    status: str
    document_type: str | None = None
    raw_text: str = ""
    data: dict[str, Any] = Field(default_factory=dict)
    confidence: dict[str, float] = Field(default_factory=dict)
    pages: list[dict[str, Any]] = Field(default_factory=list)
    bounding_boxes: list[dict[str, Any]] = Field(default_factory=list)
    highlights: dict[str, Any] = Field(default_factory=dict)

