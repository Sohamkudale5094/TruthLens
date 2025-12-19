
from fastapi.routing import APIRouter
from fastapi import Depends,UploadFile,File
from src.utils.constants.file_types import FileTypes
from src.services.extract_content import extract_text_based_on_type
from src.services.document_upload import FileUpload
from src.models.session import get_db
from sqlalchemy.orm import Session
from pathlib import Path
# from src.repository.document import DocumentRepo

from src.services.create_embedding import generate_embedding
from src.services.document_embedding import EmbeddingService
from src.utils.config import CHUNKING_OVERLAP,CHUNKING_SIZE
from src.services.create_chunks import chunk_by_words
from src.services.create_summary import create_summary
from src.services.document_summary import SummaryService



router=APIRouter(tags=["File Upload"])

UPLOAD_DIR=FileTypes.UPLOAD_DIR

summary_service=SummaryService()
embedding_service=EmbeddingService()



@router.post("/uploadfile/")

async def create_upload_file(file: UploadFile = File(...),db:Session=Depends(get_db)):
    
    file_full_path=FileUpload(UPLOAD_DIR,file)
    file_name=Path(file_full_path).name
    summary_service.get_by_name(file_name,db)
    text=extract_text_based_on_type(file_full_path)
    llm_summary=create_summary(text)
    save_summary=summary_service.save(file_name,llm_summary,db)
    chunks=chunk_by_words(text,CHUNKING_SIZE,CHUNKING_OVERLAP)
    # chunks=chunk_text(text,CHUNKING_SIZE,CHUNKING_OVERLAP)
    print("CHUNKSSS",chunks)

    embeddings=generate_embedding(chunks)
    embedding_service.store_embedding(save_summary.id,save_summary.document_name,llm_summary,chunks,embeddings,db)

    return {
        "msg":f"Sucessfully stored {file_name}",
        "Summary": llm_summary["summary"]
    }
