from src.database.config import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime

class Ticket(Base):
    __tablename__ = "tickets"
    
    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, nullable=False)
    # user_id = Column(Integer, nullable=False)
    price = Column(Integer, nullable=False)
    quantity = Column(Integer, nullable=False)
    ticket_type = Column(String(20), nullable=False)
    # is_active = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    