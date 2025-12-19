
from sqlalchemy import Column,String,UUID,DateTime


from .session import Base
import uuid
from sqlalchemy.sql import func


class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    chat_id = Column(UUID,nullable=False)
    role = Column(String,nullable=False) 
    message = Column(String,nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)
