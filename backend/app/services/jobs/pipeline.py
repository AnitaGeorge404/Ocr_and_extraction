from datetime import datetime, timezone

from app.models.document import Document
from app.models.extracted_entity import ExtractedEntity
from app.models.ocr_result import OCRResult
from app.models.processing_job import ProcessingJob
from app.repositories.document_repository import DocumentRepository
from app.services.extraction.service import ExtractionService
from app.services.ocr.engine import PaddleOCREngine
from app.services.ocr.layout import LayoutAnalyzer
from app.services.ocr.preprocessing import ImagePreprocessor


class OCRPipeline:
    def __init__(self, repository: DocumentRepository) -> None:
        self.repository = repository
        self.preprocessor = ImagePreprocessor()
        self.ocr_engine = PaddleOCREngine()
        self.layout_analyzer = LayoutAnalyzer()
        self.extraction_service = ExtractionService()

    async def run(self, document: Document, job: ProcessingJob) -> None:
        job.started_at = datetime.now(timezone.utc)
        job.attempt_count += 1
        pages = self.preprocessor.preprocess(document.storage_path)
        ocr_payload = self.ocr_engine.extract(pages)
        if ocr_payload.average_confidence < 0.5:
            pages = self.preprocessor.preprocess(document.storage_path)
            ocr_payload = self.ocr_engine.extract(pages)
        layout_payload = self.layout_analyzer.analyze(ocr_payload)
        extraction_payload = await self.extraction_service.extract(ocr_payload, layout_payload)

        self.repository.upsert_ocr_result(
            OCRResult(
                document_id=document.id,
                raw_text=ocr_payload.text,
                pages_json=ocr_payload.pages,
                bounding_boxes_json=ocr_payload.bounding_boxes,
                average_confidence=ocr_payload.average_confidence,
            )
        )
        self.repository.upsert_extracted_entity(
            ExtractedEntity(
                document_id=document.id,
                schema_name=extraction_payload.schema_name,
                data_json=extraction_payload.data,
                confidence_json=extraction_payload.confidence,
                highlights_json=extraction_payload.highlights,
            )
        )
        document.status = "completed"
        document.document_type = extraction_payload.schema_name
        document.search_vector = f"{document.filename} {ocr_payload.text}"
        job.status = "completed"
        job.completed_at = datetime.now(timezone.utc)

