from fastapi import APIRouter

event_router = APIRouter(tags=["events"])

@event_router.get("")
def get_all_events_handler():
    return {"message": "All events endpoint"}

@event_router.get("/{event_id}")
def get_event_handler(event_id: int):
    return {"message": f"Get event {event_id}"}

@event_router.post("")
def create_event_handler():
    return {"message": "Create event endpoint"}
