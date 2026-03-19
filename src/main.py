from contextlib import asynccontextmanager
from fastapi import FastAPI
from dotenv import load_dotenv
import os


from src.routes import authentication_routes,events_routes,ai_assistant_routes
from src import models


load_dotenv()
VERSION = os.getenv("APP_VERSION")


app = FastAPI(version=VERSION)

@app.get("/health")
def read_root():
    return {"message":"App is running just fine",
            "version": VERSION}
    
    
app.include_router(events_routes.event_router, prefix="/events")
app.include_router(authentication_routes.auth_router, prefix="/auth")
app.include_router(ai_assistant_routes.ai_router, prefix="/ai")
    
    
    


    

    