from sqlalchemy.orm import Session  
from schemas import ContactCreate, ContactUpdate
from models import Contact
from sqlalchemy import select, update, delete

class ContactService:
    def __init__(self, db : Session):
        
        self.db = db

    def create_contact(self, data: ContactCreate):
        
        new_contact = Contact(name = data.name , email = data.email, message = data.message)
        self.db.add(new_contact)
        self.db.commit()
        return new_contact

    def get_contacts(self):
        
        statement = select(Contact)
        return self.db.scalars(statement).all()

    def update_contact(self, contact_id: int, data: ContactUpdate) -> Contact | None:
        statement = (
            update(Contact)
            .where(Contact.id == contact_id)
            .values(
                name=data.name,
                email=data.email,
                message=data.message,
            )
            .returning(Contact)
        )
        updated_contact = self.db.execute(statement).scalar_one_or_none()
        self.db.commit()
        return updated_contact

        
    def delete_contact(self, contact_id: int) -> bool:
        statement = delete(Contact).where(Contact.id == contact_id)
        result = self.db.execute(statement)
        self.db.commit()
        return result.rowcount > 0 # type: ignore false is success true