from src.models.session import Base
from sqlalchemy import Column,UUID,Text,String,DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from pgvector.sqlalchemy import Vector



import uuid

class DocumentSummary(Base):
    __tablename__="documents_summary"
    id=Column(UUID,primary_key=True,default=uuid.uuid4)
    document_name=Column(String,nullable=False)
    summary=Column(Text,nullable=False)
    embeddings_stored=Column(Vector(384), nullable=False)
    uploaded_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)

    embeddings_table=relationship("Embedding",back_populates="summary_table")
