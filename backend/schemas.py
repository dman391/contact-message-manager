from pydantic import BaseModel, Field, ConfigDict, EmailStr
from datetime import datetime

class ContactCreate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True, from_attributes=True)
    name : str = Field(min_length = 1 , max_length = 100)
    email : EmailStr = Field(max_length = 254) 
    message : str = Field(min_length = 1 , max_length = 500)


class ContactUpdate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True, from_attributes=True)    
    name : str | None = Field(default = None, min_length = 1 , max_length = 100)
    email : EmailStr | None = Field(default = None, max_length = 254)
    message : str | None = Field(default = None,min_length = 1 , max_length = 500 )

class ContactResponse(BaseModel):

    id : int
    name : str 
    email : EmailStr
    message : str
    created_at : datetime
