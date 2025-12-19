from src.services.text_extraction import TextExctaction
from fastapi import HTTPException
from src.utils.constants.response import ErrorMsg

def extract_text_based_on_type(path):
    try:
        if path.endswith(".pdf"):
            return TextExctaction.extract_pdf(path)
        if path.endswith(".txt"):
            return TextExctaction.extract_txt(path)
        
    except Exception as e:
         raise HTTPException(status_code=500,detail=ErrorMsg.INTERNAL_SERVER_ERROR)
    