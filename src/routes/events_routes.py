from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.services.events  import get_event_by_id_service, create_event_service
from src.schemae.events_schema import EventCreate
from src.database import get_db
from src.models import Event


event_router = APIRouter(tags=["events"])

@event_router.get("")
def get_all_events_handler(db:Session = Depends(get_db)):
    try:
        events =db.query(Event).all()
        return {"message": "fetched all events", "success":True,"data":events}
    except Exception as e:
        return {"message": "Error fetching events", "success":False,"data":None}

@event_router.get("/{event_id}")
def get_event_handler(event_id: int,db:Session = Depends(get_db)):
    try:
        response  = get_event_by_id_service(event_id,db)
        if response:
            return {"message": f"Get event {event_id}","success":True,"data":response}
        return {"message": f"Event {event_id} not found","success":False,"data":None}
    except Exception as e:
        return {"message": "Error fetching event", "success":False,"data":None}

# @event_router.post("")
# def create_event_handler(payload: EventCreate,db:Session = Depends(get_db)):
#     # print(payload.model_dump())
#     # event = Event(name=payload.name,description=payload.description,date=payload.date,location=payload.location,image=payload.image_url,owner=payload.owner_id) #     pre_event = payload.model_dump()
#     del pre_event["image_url"]
#     del pre_event["owner_id"]
#     event = Event(**pre_event,owner=payload.owner_id,image=payload.image_url)
#     db.add(event)
#     db.commit()
#     db.refresh(event)
#     return {"message": "Event created successfully","success":True,"data":event}


@event_router.post("")
def create_event_handler(payload: EventCreate,db:Session = Depends(get_db)):
    event = create_event_service(payload,db)
    return {"message": "Event created successfully","success":True,"data":event}
