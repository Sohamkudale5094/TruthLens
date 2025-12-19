from src.repository.user import UserRepo
from sqlalchemy.orm import Session
from fastapi import HTTPException
from uuid import uuid4

user_repo=UserRepo()

class UserService:
    def add_user(self,username,db:Session):
        try:
            fetch_user=user_repo.get_user_by_username(username,db)
            if fetch_user:
                return fetch_user

            chat_id=uuid4()
            return user_repo.add_user(chat_id,username,db)
                

        except Exception as e:
            raise HTTPException(status_code=500,detail=str(e))
        
