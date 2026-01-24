from src.database.config import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime


class Event(Base):
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    date = Column(DateTime, nullable=False)
    location = Column(String(100), nullable=False)
    description = Column(String(255), nullable=False)
    image = Column(String(255), nullable=False)
    owner = Column(Integer, nullable=False)