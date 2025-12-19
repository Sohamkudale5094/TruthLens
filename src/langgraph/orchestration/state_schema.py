from typing import TypedDict, List, Optional
from uuid import UUID


    
class ChatState(TypedDict):
    chat_id:UUID
    user_question:str
    chat_history:str
    rephrased_question:str
    retrieved_chunks: List[str]
    route:str
    document_ids:List[UUID]
    final_context: Optional[str]
    final_answer: Optional[str]
























# class SummaryMatch(TypedDict):
#     document_id: UUID
#     document_name: str
#     uploaded_at: datetime
#     score: float


# class ChunkMatch(TypedDict):
#     document_id: UUID
#     document_name: str
#     chunk: str
#     score: float


# class ChatState(TypedDict):
#     # -------- Input --------
#     chat_id: UUID
#     user_question: str

#     # -------- Embedding --------
#     question_embedding: Optional[List[float]]

#     # -------- Summary Search --------
#     matched_summaries: Optional[List[SummaryMatch]]
#     document_ids: Optional[List[UUID]]

#     # -------- Chunk Search --------
#     retrieved_chunks: Optional[List[ChunkMatch]]

#     # -------- Context & Answer --------
#     final_context: Optional[str]
#     final_answer: Optional[str]

#     # -------- Routing --------
#     route: Optional[str]


