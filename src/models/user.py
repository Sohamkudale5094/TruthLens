
from sqlalchemy import Column,String,UUID
from sqlalchemy.orm import relationship
from .session import Base
import uuid


class User(Base):
    __tablename__ = "user_ids"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    username=Column(String,nullable=False)



    # chat_history=relationship("ChatHistory",back_populates="user")

