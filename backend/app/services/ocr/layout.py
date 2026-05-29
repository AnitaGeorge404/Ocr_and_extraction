from app.schemas.pipeline import LayoutPayload, OCRPayload


class LayoutAnalyzer:
    def analyze(self, ocr_payload: OCRPayload) -> LayoutPayload:
        headings = [box for box in ocr_payload.bounding_boxes if box["text"].isupper()]
        labels = [box for box in ocr_payload.bounding_boxes if ":" in box["text"]]
        values = [box for box in ocr_payload.bounding_boxes if ":" not in box["text"]]
        return LayoutPayload(
            headings=headings,
            tables=[],
            paragraphs=[],
            labels=labels,
            values=values,
        )

