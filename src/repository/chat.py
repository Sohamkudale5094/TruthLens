from sqlalchemy.orm import Session
from src.models.chat_history import ChatHistory

class ChatRepo:
    def add_chat(self,chat_id,role,message,db:Session):
        new_chat=ChatHistory(
            chat_id=chat_id,
            role=role,
            message=message
        )
        db.add(new_chat)
        db.commit()
        db.refresh(new_chat)
        return new_chat
    
    def get_all_chat(self,chat_id,db:Session):
        all_chats=db.query(ChatHistory.role,ChatHistory.message).filter(ChatHistory.chat_id==chat_id).order_by(ChatHistory.created_at.desc()).limit(4).all()

        all_chats=all_chats[::-1]

        return all_chats