from pydantic import BaseModel

class EventCreate(BaseModel):
    name:str
    description:str
    date:str
    location:str
    image_url:str
    owner_id:int
    
    