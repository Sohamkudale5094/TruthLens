from src.models.document_embeddings import Embedding


from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from uuid import UUID
from datetime import datetime, timezone


class EmbeddingRepository:

    def add_embedding(self,document_id: UUID,document_name: str,chunk_text: str,text_embedding: list[float],uploaded_at: datetime,db:Session):

        try:
            embedding = Embedding(
                document_id=document_id,
                document_name=document_name,
                chunks=chunk_text,
                text_embeddings=text_embedding,
                uploaded_at=uploaded_at
            )
            db.add(embedding)
            db.commit()
            db.refresh(embedding)
            return embedding
        except Exception as e:
            raise RuntimeError(f"Failed to insert embedding: {e}")
