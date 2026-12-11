from database import Base, engine 
from models import Contact

Base.metadata.create_all(engine)