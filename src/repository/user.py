from sqlalchemy.orm import Session
from src.models.user import User




class UserRepo:
    def add_user(self,chat_id,username,db:Session):
            new_user=User(
                id=chat_id,
                username=username
            )
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            return new_user
    
    def get_user_by_username(self,username,db:Session):
            user_fetch=db.query(User).filter(User.username==username).first()
            return user_fetch
