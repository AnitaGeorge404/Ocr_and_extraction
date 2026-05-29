from dataclasses import dataclass, field
from typing import Any


@dataclass
class UploadedAsset:
    filename: str
    storage_path: str
    mime_type: str
    size_bytes: int


@dataclass
class PreprocessedPage:
    page_number: int
    path: str
    width: int
    height: int


@dataclass
class OCRToken:
    text: str
    confidence: float
    polygon: list[list[float]]
    page: int


@dataclass
class OCRPayload:
    text: str
    bounding_boxes: list[dict[str, Any]] = field(default_factory=list)
    pages: list[dict[str, Any]] = field(default_factory=list)
    average_confidence: float = 0.0


@dataclass
class LayoutPayload:
    headings: list[dict[str, Any]] = field(default_factory=list)
    tables: list[dict[str, Any]] = field(default_factory=list)
    paragraphs: list[dict[str, Any]] = field(default_factory=list)
    labels: list[dict[str, Any]] = field(default_factory=list)
    values: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class ExtractionPayload:
    schema_name: str
    data: dict[str, Any]
    confidence: dict[str, float]
    highlights: dict[str, Any]

