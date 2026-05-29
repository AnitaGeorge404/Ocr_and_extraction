from app.core.config import get_settings
from app.schemas.pipeline import ExtractionPayload, LayoutPayload, OCRPayload
from app.services.extraction.providers import GeminiProvider, GroqProvider, OpenAIProvider


SCHEMA_LIBRARY = {
    "aadhaar": {
        "holder": {"name": "", "fatherName": "", "dob": ""},
        "credential": {"degree": "", "institution": "", "year": "", "cgpa": ""},
        "issuer": {"name": "UIDAI"},
    },
    "pan": {
        "holder": {"name": "", "fatherName": "", "dob": ""},
        "credential": {"degree": "", "institution": "", "year": "", "cgpa": ""},
        "issuer": {"name": "Income Tax Department"},
    },
    "degree_certificate": {
        "holder": {"name": "", "fatherName": "", "dob": ""},
        "credential": {"degree": "", "institution": "", "year": "", "cgpa": ""},
        "issuer": {"name": ""},
    },
    "marksheet": {
        "holder": {"name": "", "fatherName": "", "dob": ""},
        "credential": {"degree": "", "institution": "", "year": "", "cgpa": ""},
        "issuer": {"name": ""},
    },
    "resume": {
        "holder": {"name": "", "fatherName": "", "dob": ""},
        "credential": {"degree": "", "institution": "", "year": "", "cgpa": ""},
        "issuer": {"name": ""},
    },
}


class ExtractionService:
    def __init__(self) -> None:
        settings = get_settings()
        providers = {
            "openai": OpenAIProvider(),
            "gemini": GeminiProvider(),
            "groq": GroqProvider(),
        }
        self.provider = providers.get(settings.llm_provider, OpenAIProvider())

    async def extract(self, ocr_payload: OCRPayload, layout_payload: LayoutPayload) -> ExtractionPayload:
        document_type = self._infer_type(ocr_payload.text)
        schema = SCHEMA_LIBRARY[document_type]
        prompt = self._render_prompt(document_type=document_type, schema=schema, ocr_text=ocr_payload.text)
        _provider_response = await self.provider.extract(prompt)
        data = self._heuristic_extract(schema, ocr_payload.text)
        confidence = self._build_confidence(data, ocr_payload.average_confidence)
        highlights = self._build_highlights(data, ocr_payload)
        return ExtractionPayload(
            schema_name=document_type,
            data=data,
            confidence=confidence,
            highlights=highlights,
        )

    def _infer_type(self, text: str) -> str:
        lower = text.lower()
        if "aadhaar" in lower:
            return "aadhaar"
        if "income tax" in lower or "permanent account number" in lower:
            return "pan"
        if "curriculum vitae" in lower or "experience" in lower:
            return "resume"
        if "mark sheet" in lower:
            return "marksheet"
        return "degree_certificate"

    def _render_prompt(self, document_type: str, schema: dict, ocr_text: str) -> str:
        return (
            f"Extract structured fields for document type '{document_type}'. "
            f"Target schema: {schema}. OCR text: {ocr_text[:4000]}"
        )

    def _heuristic_extract(self, schema: dict, text: str) -> dict:
        populated = schema.copy()
        first_line = next((line.strip() for line in text.splitlines() if line.strip()), "Unknown")
        populated["holder"]["name"] = first_line[:120]
        if "university" in text.lower():
            populated["credential"]["institution"] = "Detected University"
        return populated

    def _build_confidence(self, data: dict, ocr_confidence: float) -> dict[str, float]:
        confidence: dict[str, float] = {}
        for section in data.values():
            if isinstance(section, dict):
                for field, value in section.items():
                    validation_score = 1.0 if value else 0.4
                    llm_score = 0.85 if value else 0.3
                    total = (ocr_confidence * 0.45) + (llm_score * 100 * 0.35) + (validation_score * 100 * 0.2)
                    confidence[field] = round(min(total, 99.0), 2)
        return confidence

    def _build_highlights(self, data: dict, ocr_payload: OCRPayload) -> dict:
        highlights: dict[str, dict] = {}
        for field in ["name", "degree", "institution", "year", "cgpa", "dob", "fatherName"]:
            match = next((box for box in ocr_payload.bounding_boxes if field.lower() in box["text"].lower()), None)
            if match:
                highlights[field] = match
        return highlights

