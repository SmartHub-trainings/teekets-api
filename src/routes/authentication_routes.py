from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from src.services.authentication.registration_service import registeration_service
from src.schemae.users_schema import UserCreate, UserLogin
from src.database import get_db
from src.services.authentication.login_service import login_service
auth_router = APIRouter(tags=["authentication"])



@auth_router.post("/register")
def register_handler(payload:UserCreate,db:Session=Depends(get_db)):
    is_success,status_code,result =  registeration_service(payload,db)
    if not is_success:
        return  {"message":result,"status_code":status_code,"success":is_success}
    return {"message": "Register endpoint","data":result,"status_code":status_code,"success":is_success}

@auth_router.post("/login")
def login_handler(payload:UserLogin,db:Session=Depends(get_db)):
    is_success,status_code,result =  login_service(payload,db)
    if not is_success:
        return  {"message":result,"status_code":status_code,"success":is_success}
    return {"message": "Login endpoint","data":result,"status_code":status_code,"success":is_success}
