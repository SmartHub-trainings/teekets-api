from sqlalchemy.orm import Session

from src.models import Event


def get_event_by_id_service(event_id:int,db:Session):
    event = db.query(Event).filter(Event.id == event_id).first()
    print(event)
    return event
    