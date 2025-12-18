from fastapi import APIRouter


from src.services.authentication.registration_service import registeration_service
from src.schemae.users_schema import UserCreate

auth_router = APIRouter(tags=["authentication"])



@auth_router.post("/register")
def register_handler(payload:UserCreate):
    user =registeration_service(payload)
    return {"message": "Register endpoint","data":user}

@auth_router.post("/login")
def login_handler():
    return {"message": "Login endpoint"}
