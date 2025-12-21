from pydantic import BaseModel,Field
from typing import Optional


class FileSummaryOutput(BaseModel):
    summary:str=Field(description="contain text summary ")
    version:Optional[str]=Field(description="file version")
    last_updated_date:Optional[str]=Field(description="date")

class ResponseFormat(BaseModel):
    response:str

class AgentName(BaseModel):
    agent_name:str=Field(description="agent name")


class ChatHistorySummary(BaseModel):
    summary:str=Field(description="summary of chats ")

class QuestionRephrase(BaseModel):
    question:str=Field(description="rephrased question")


class FinalAnswer(BaseModel):
    answer1:str=Field(description="answer generated")
    answer2:Optional[str]=Field(description="If another answer is also generated")
    reason:str=Field(description="Reason for this answer")
    citations:list[str]=Field(description="File name from which it has find that answer")

    
    # class Config:
    #     exclude_none = True