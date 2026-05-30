from pathlib import Path
import logging

from app.schemas.pipeline import OCRPayload, PreprocessedPage

logger = logging.getLogger(__name__)


class PaddleOCREngine:
    def __init__(self) -> None:
        self._engine = None

    def _load_engine(self) -> None:
        if self._engine is not None:
            return
        try:
            from paddleocr import PaddleOCR

            self._engine = PaddleOCR(use_angle_cls=True, lang="en")
        except Exception as exc:
            logger.exception("PaddleOCR failed to initialize; using fallback OCR mode.")
            self._engine = False

    def extract(self, pages: list[PreprocessedPage]) -> OCRPayload:
        self._load_engine()
        if not self._engine:
            return self._fallback_extract(pages)

        bounding_boxes: list[dict] = []
        page_payloads: list[dict] = []
        full_text: list[str] = []
        confidences: list[float] = []

        for page in pages:
            result = self._engine.ocr(page.path, cls=True)
            page_lines: list[str] = []
            for line in result[0] if result else []:
                polygon = [[float(x), float(y)] for x, y in line[0]]
                text = line[1][0]
                confidence = float(line[1][1])
                page_lines.append(text)
                confidences.append(confidence)
                bounding_boxes.append(
                    {
                        "text": text,
                        "confidence": confidence,
                        "polygon": polygon,
                        "page": page.page_number,
                    }
                )
            joined = " ".join(page_lines)
            full_text.append(joined)
            page_payloads.append(
                {
                    "page_number": page.page_number,
                    "width": page.width,
                    "height": page.height,
                    "text": joined,
                    "average_confidence": sum(confidences) / len(confidences) if confidences else 0.0,
                }
            )

        average_confidence = sum(confidences) / len(confidences) if confidences else 0.0
        return OCRPayload(
            text="\n".join(full_text),
            bounding_boxes=bounding_boxes,
            pages=page_payloads,
            average_confidence=average_confidence,
        )

    def _fallback_extract(self, pages: list[PreprocessedPage]) -> OCRPayload:
        return OCRPayload(
            text=f"OCR fallback for {', '.join(Path(page.path).name for page in pages)}",
            bounding_boxes=[],
            pages=[
                {
                    "page_number": page.page_number,
                    "width": page.width,
                    "height": page.height,
                    "text": "",
                    "average_confidence": 0.0,
                }
                for page in pages
            ],
            average_confidence=0.0,
        )
