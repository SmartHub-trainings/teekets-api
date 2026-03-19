

from sqlalchemy.orm import Session
from src.schemae.events_schema import EventCreate
from src.models import Event

def create_event_service(payload: EventCreate,user_id:int,db:Session):
    try:
        print({"user_id": user_id})

        pre_event = payload.model_dump()
        del pre_event["image_url"]
        event = Event(**pre_event,owner=user_id,image=payload.image_url)
        db.add(event)
        db.commit()
        db.refresh(event)
    except Exception as e:
        print(e)
        return None
    else:

        return event



