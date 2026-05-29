from sqlalchemy import Float, ForeignKey, JSON, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class OCRResult(Base, TimestampMixin):
    __tablename__ = "ocr_results"

    document_id: Mapped[str] = mapped_column(ForeignKey("documents.id"), nullable=False)
    raw_text: Mapped[str] = mapped_column(Text, nullable=False)
    pages_json: Mapped[list[dict]] = mapped_column(JSON, nullable=False, default=list)
    bounding_boxes_json: Mapped[list[dict]] = mapped_column(JSON, nullable=False, default=list)
    average_confidence: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)

    document = relationship("Document", back_populates="ocr_result")

