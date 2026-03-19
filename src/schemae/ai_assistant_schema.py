from pydantic import BaseModel

class AiEventGenerator(BaseModel):
    content:str
    