from src.models.session import Base
from sqlalchemy import Column,UUID,Text,ForeignKey,String,DateTime
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector
from sqlalchemy.sql import func

import uuid

class Embedding(Base):
    __tablename__="documents_embeddings"
    id=Column(UUID,primary_key=True,default=uuid.uuid4)
    document_id=Column(UUID,ForeignKey("documents_summary.id"),nullable=False)
    chunks=Column(Text,nullable=False)
    text_embeddings=Column(Vector(384), nullable=False)
    document_name = Column(String, nullable=False)
    uploaded_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    summary_table=relationship("DocumentSummary",back_populates="embeddings_table")

