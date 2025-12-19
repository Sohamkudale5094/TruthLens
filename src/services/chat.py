from sqlalchemy.orm import Session
from src.repository.chat import ChatRepo
from fastapi import HTTPException
from src.utils.constants.response import ErrorMsg
chat_repo=ChatRepo()


class ChatService():
    def add_chat(self,chat_id,role,message,db:Session):
        try:

            new_chat=chat_repo.add_chat(chat_id,role,message,db)
            return new_chat

        except Exception:
            raise HTTPException (status_code=500,detail=ErrorMsg.INTERNAL_SERVER_ERROR)
        
    def get_chats(self,chat_id,db:Session):
        try:
            all_chats=chat_repo.get_all_chat(chat_id,db)
            return all_chats
        except Exception:
            raise HTTPException (status_code=500,detail=ErrorMsg.INTERNAL_SERVER_ERROR)
    