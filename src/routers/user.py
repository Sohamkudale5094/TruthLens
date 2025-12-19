
from fastapi.routing import APIRouter
from fastapi import Depends

from src.models.session import get_db
from sqlalchemy.orm import Session

from fastapi import HTTPException
from pydantic import EmailStr
from src.services.user import UserService


user_service=UserService()


router=APIRouter(tags=["Register"])


@router.post("/get_user_id")
async def register(username:EmailStr,db:Session=Depends(get_db)):
    try:

        new_user=user_service.add_user(username,db)
        
        return {
            "chat_id":new_user.id,
            "username":new_user.username
        }
    
    except Exception as e:
        raise HTTPException (status_code=500,detail=str(e))
    


