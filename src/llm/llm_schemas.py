from pydantic import BaseModel,Field
from typing import Optional


class FileSummaryOutput(BaseModel):
    summary:str=Field(description="contain text summary ")
    version:Optional[str]=Field(description="file version")
    last_updated_date:Optional[str]=Field(description="date")

class ResponseFormat(BaseModel):
    response:str

class FinalAnswer(BaseModel):
    answer1:str
    answer2:Optional[str]=None
    reason:str
    citations:list[str]

    
    class Config:
        exclude_none = True