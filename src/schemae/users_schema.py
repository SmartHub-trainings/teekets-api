from enum import Enum
from http import HTTPStatus
from fastapi import HTTPException
from pydantic import BaseModel, model_validator
from typing import Optional


class UserRole (str,Enum):
    CUSTOMER="customer"
    ORGANIZER="organizer"
    ADMIN="admin"


class UserBase(BaseModel):
    email:str
    password:str
    
class UserCreate(UserBase):
    first_name:str
    last_name:str
    confirm_password:str
    role: Optional[UserRole] = UserRole.ORGANIZER
    
    @model_validator(mode="after")
    def validate_password(self):
        password = self.password
        confirm_password=self.confirm_password
        if password !=confirm_password:
            raise HTTPException(HTTPStatus.BAD_REQUEST,detail="Passwords do not match")
        return self
    
class UserLogin(UserBase):
    pass
        
    
   