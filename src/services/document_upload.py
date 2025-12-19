from fastapi import  UploadFile,File
from src.utils.constants.file_types import FileTypes
from src.utils.constants.response import ErrorMsg
import os
from fastapi import HTTPException


def FileUpload(UPLOAD_DIR,file: UploadFile=File()):
        if file.content_type not in [FileTypes.TXT,FileTypes.PDF]:
            raise HTTPException (status_code=403,detail=ErrorMsg.INVALID_FILES)
        if not os.path.exists(UPLOAD_DIR):
            os.makedirs(UPLOAD_DIR)
        
        file_path=os.path.join(UPLOAD_DIR,file.filename)
        with open(file_path, "wb") as f:
            f.write(file.file.read()) 

        return file_path
    
