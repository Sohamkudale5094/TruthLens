
from fastapi.routing import APIRouter

from fastapi import Depends,HTTPException

from src.models.session import get_db
from sqlalchemy.orm import Session
from src.langgraph.orchestration.graph_chat import chat_graph
from src.services.final_answer import final_answer_str
from src.services.chat import ChatService

from uuid import UUID

chat_service=ChatService()

router=APIRouter(tags=["Chats"])



@router.post("/chat_by_id")
async def chat(chat_id: UUID, message: str,db: Session = Depends(get_db)):
    try:

        chat_history = chat_service.get_chats(chat_id,db)


        state = {
            "chat_id":chat_id,
            "chat_history": chat_history,
            "user_question": message.lower(),
        }
        print("Router State",state)

        # print(chat_graph.get_graph().draw_mermaid())
        result = chat_graph.invoke(state)


            
        final_answer=final_answer_str(result["final_answer"])

        chat_service.add_chat(chat_id, "user", message, db)

        chat_service.add_chat(chat_id, "assistant", final_answer, db)
        

        return {
            "chat_id": chat_id,
            "question": message,
            "answer": result["final_answer"]
        }
    except Exception as e:
        print("<<ERROR>>",str(e))
        raise HTTPException (status_code=500,detail="Internal Server Error")



# who must be notified during SEV-1 incident?

# what qualifies as SEV-1 incident?

# 88e69a5e-5ca5-402c-85ae-9aed68258320

# What mechanisms are used to version public APIs?