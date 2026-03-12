from src.database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False)
    password = Column(String, nullable=False)
    role = Column(String(10), nullable=False)
    is_active = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    
    
    '''"data": {
    "email": "smith@gmail.com",
    "password": "$2b$12$yajlJlSxYf7.r5807El9R.Y1M4RF/Ok1z320f5uebXSc5PISvFWK6",
    "first_name": "George",
    "last_name": "Smith",
    "role": "organizer",
    "created_at": "2026-02-28T20:49:37.580206",
    "updated_at": "2026-02-28T20:49:37.580206",
    "is_active": false
  }'''
    