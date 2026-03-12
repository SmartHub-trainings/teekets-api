

from sqlalchemy.orm import Session
from src.schemae.events_schema import EventCreate
from src.models import Event

def create_event_service(payload: EventCreate,db:Session):
    pre_event = payload.model_dump()
    del pre_event["image_url"]
    del pre_event["owner_id"]
    event = Event(**pre_event,owner=payload.owner_id,image=payload.image_url)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event



