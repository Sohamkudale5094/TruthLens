from src.repository.document_summary import SummaryRepo
from src.services.create_embedding import generate_embedding
from src.services.date_parser import date_timestamp_format
from fastapi import HTTPException
from sqlalchemy.orm import Session

summary_repo=SummaryRepo()


class SummaryService:
    def save(self,document_name:str,summary:dict,db:Session):
        summary_embedding=generate_embedding(summary["summary"])
        summary_text=summary["summary"]
        uploaded_at=date_timestamp_format(summary["last_updated_date"])
        
        save_summary=summary_repo.save(document_name,summary_text,summary_embedding,uploaded_at,db)
        return save_summary

    def get_by_name(self,document_name,db:Session):
        fetch_document=summary_repo.get_by_name(document_name,db)
        if fetch_document:
            raise HTTPException (status_code=409,detail=f"Document {document_name} already present")
        return fetch_document




