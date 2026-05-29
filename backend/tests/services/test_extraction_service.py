import pytest

from app.schemas.pipeline import LayoutPayload, OCRPayload
from app.services.extraction.service import ExtractionService


@pytest.mark.asyncio
async def test_extraction_service_returns_dynamic_schema() -> None:
    service = ExtractionService()
    payload = OCRPayload(
        text="Aadhaar Government of India\nAnita George",
        average_confidence=0.91,
        bounding_boxes=[
            {"text": "name", "confidence": 0.91, "polygon": [[0, 0], [1, 0], [1, 1], [0, 1]], "page": 1}
        ],
        pages=[],
    )

    result = await service.extract(payload, LayoutPayload())

    assert result.schema_name == "aadhaar"
    assert "holder" in result.data
    assert "name" in result.confidence

