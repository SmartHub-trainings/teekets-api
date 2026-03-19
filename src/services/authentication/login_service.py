from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from passlib.context import CryptContext
from src.schemae.users_schema import UserLogin
from src.models import User
from dotenv import load_dotenv
import os

load_dotenv()

JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def login_service(payload:UserLogin,db:Session):
    user=payload.dict()


    try:
        user_exists =db.query(User).filter(User.email == user["email"]).first()  
        if not user_exists:
            return False ,401, "Invalid credentials"
        
        is_password =  pwd_context.verify(user["password"],user_exists.password)
        # print({"hashed_password":hashed_password})
    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail=str(e))
    
    if not is_password:
        return False ,401, "Invalid credentials"

    del user_exists.password

    token = jwt.encode({"sub":str(user_exists.id)},JWT_SECRET,algorithm=JWT_ALGORITHM)

    

    return True,200,{"user":user_exists,"access_token":token}