from sqlalchemy import BigInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Document(Base, TimestampMixin):
    __tablename__ = "documents"

    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_path: Mapped[str] = mapped_column(String(1024), nullable=False)
    mime_type: Mapped[str] = mapped_column(String(128), nullable=False)
    size_bytes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="processing")
    document_type: Mapped[str | None] = mapped_column(String(64), nullable=True)
    search_vector: Mapped[str | None] = mapped_column(Text, nullable=True)

    ocr_result = relationship("OCRResult", back_populates="document", uselist=False)
    extracted_entity = relationship("ExtractedEntity", back_populates="document", uselist=False)
    processing_jobs = relationship("ProcessingJob", back_populates="document")

