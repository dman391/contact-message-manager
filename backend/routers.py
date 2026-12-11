from fastapi import APIRouter
from schemas import ContactCreate,ContactResponse,ContactUpdate
from database import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
from services import ContactService

router = APIRouter(prefix = "/contacts", tags = ["contact"])

@router.post("/createContact", response_model=ContactResponse, status_code=201) #works 
def create_category(
    data : ContactCreate,
    db : Session = Depends(get_db)):

    contact = ContactService(db)
    return contact.create_contact(data)

@router.get("/getContact", response_model= list[ContactResponse], status_code=200)
def get_category(
    db : Session = Depends(get_db)):
    contact = ContactService(db)
    return contact.get_contacts()

@router.put("/putContact/{id}", response_model=ContactResponse, status_code=200)
def update_contact(id: int, data : ContactUpdate, db : Session = Depends(get_db)):
    contact = ContactService(db)
    return contact.update_contact(id, data)

@router.delete("/deleteContact/{id}", status_code=204)
def delete_contact(id : int, db : Session = Depends(get_db)):
    contact = ContactService(db)
    return contact.delete_contact(id)


