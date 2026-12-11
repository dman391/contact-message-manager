from database import Base, engine 
from fastapi import FastAPI
from routers import router 


Base.metadata.create_all(engine)
app = FastAPI(title = "contact_message_manager")
app.include_router(router)

@app.get("/")
def read_root():
    return {"message" : "Welcome to the inventory mangment API"}

@app.get("/health")
def read_health():
    return {"status": "healthy"}