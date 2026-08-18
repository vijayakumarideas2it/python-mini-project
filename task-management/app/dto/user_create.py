from pydantic import BaseModel, EmailStr

class CreateUser(BaseModel):
    id : int = 0
    name: str
    email: EmailStr