from datetime import datetime, timezone
from uuid import UUID
from sqlalchemy.orm import Session

from src.repository.document_embedding import EmbeddingRepository
from src.services.date_parser import date_timestamp_format
from fastapi import HTTPException
from src.utils.constants.response import ErrorMsg


embedding_repo=EmbeddingRepository()

class EmbeddingService:
    def store_embedding(self,document_id: UUID,document_name:str,llm_summary:dict,chunk_text: list[str],text_embedding: list[float],db:Session):

        
        uploaded_at=date_timestamp_format(llm_summary["last_updated_date"])
        if not uploaded_at:
            uploaded_at = datetime.now(timezone.utc)

        try:
            for chunk_text,emb_vector in zip(chunk_text,text_embedding):
                # add_embeddings=EmbeddingRepo.add_embeddings(chat_id,chunk_text,emb_vector,db)
                embedding_record = embedding_repo.add_embedding(
                    document_id,
                    document_name,
                    chunk_text,
                    emb_vector,
                    uploaded_at,
                    db
                )
            return embedding_record
        except Exception as e:
            # print(f"[ERROR] Embedding storage failed: {e}")
            raise HTTPException(status_code=500,detail=ErrorMsg.INTERNAL_SERVER_ERROR)
