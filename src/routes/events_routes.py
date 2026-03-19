from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from src.services.events  import get_event_by_id_service, create_event_service
from src.schemae.events_schema import EventCreate
from src.database import get_db
from src.models import Event, User

from jose import jwt

from dotenv import load_dotenv
import os

load_dotenv()

JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")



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

security = HTTPBearer()
def get_current_user(credentials=Depends(security)):
    token =str(credentials.credentials)

    user = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
   
    return  user




def get_user_by_id_service(user_id: int,db:Session):
    try:
        user = db.query(User).filter(User.id == user_id).first()
        return user
    except Exception as e:
        return None

# def check_user_role( user : Depends(get_current_user),db:Session):
#     try:
#         user = db.query(User).filter(User.id == user["sub"]).first()
#         if user.role == "organizer":
#             return True
#         return False
#     except Exception as e:
#         return False


@event_router.post("")
def create_event_handler(payload: EventCreate,db:Session = Depends(get_db),
user = Depends(get_current_user)
):
    try:
        user_details = get_user_by_id_service(user["sub"],db)
        if user_details.role != "organizer":
            return {"message": "User is not an organizer", "success":False,"data":None}
        
        event = create_event_service(payload,user["sub"],db)
        print(event)
        return {"message": "Event created successfully","success":True,"data":event}
    except Exception as e:
        print(e)
        return {"message": "Error creating event", "success":False,"data":None}
