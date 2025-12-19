from sqlalchemy.orm import Session
from src.models.document_summary import DocumentSummary

from datetime import datetime


class SummaryRepo:

    def save(self,file_name:str,summary_text:str,summary_embedding:list[float],uploaded_at:datetime,db: Session):
        try:
            document=DocumentSummary(
                document_name=file_name,
                summary=summary_text,
                embeddings_stored=summary_embedding,
                uploaded_at=uploaded_at,
            )
            db.add(document)
            db.commit()
            db.refresh(document)
            return document
        except Exception as e:
            raise RuntimeError(f"Failed to insert document summary: {e}")

    def get_by_name(self, document_name,db: Session):
        return (
            db.query(DocumentSummary).filter(DocumentSummary.document_name== document_name).first()
        )
