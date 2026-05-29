from sqlalchemy import ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class ExtractedEntity(Base, TimestampMixin):
    __tablename__ = "extracted_entities"

    document_id: Mapped[str] = mapped_column(ForeignKey("documents.id"), nullable=False)
    schema_name: Mapped[str] = mapped_column(String(128), nullable=False)
    data_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    confidence_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    highlights_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)

    document = relationship("Document", back_populates="extracted_entity")
