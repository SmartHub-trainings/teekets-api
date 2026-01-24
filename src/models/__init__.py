from src.models.user_model import User
from src.models.event_model import Event
from src.models.ticket_model import Ticket

from src.database.config import Base, engine

Base.metadata.create_all(bind=engine)


