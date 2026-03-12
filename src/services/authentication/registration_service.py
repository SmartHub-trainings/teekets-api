from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from passlib.context import CryptContext
from src.models import User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def registeration_service(payload,db:Session):
    user=payload.dict()
    del user["confirm_password"]
    created_at = datetime.now()
    updated_at = created_at
    try:
        user_exists =db.query(User).filter(User.email == user["email"]).first()  
        if user_exists:
            return False ,409, "Email already exists"
        
        hashed_password =  pwd_context.hash(user["password"])
        # print({"hashed_password":hashed_password})
    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail=str(e))
    
    user = {**user,"role":user["role"].value,
            "created_at":created_at,
            "updated_at":updated_at,
            "is_active":False,
            "password":hashed_password
            }
    
    user =User(**user)
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return True,201,user