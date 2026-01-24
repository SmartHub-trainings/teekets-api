from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import Event


event_router = APIRouter(tags=["events"])

@event_router.get("")
def get_all_events_handler(db:Session = Depends(get_db)):
    events =db.query(Event).all()
    print(events)
    return {"message": "All events endpoint","data":events}

@event_router.get("/{event_id}")
def get_event_handler(event_id: int):
    return {"message": f"Get event {event_id}"}

@event_router.post("")
def create_event_handler():
    return {"message": "Create event endpoint"}
