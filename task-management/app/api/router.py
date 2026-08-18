from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.service import Service
from app.dto.user_create import CreateUser
from app.dependencies import get_db

api_router = APIRouter()

@api_router.post("/user/register")
def create_user(request: CreateUser,
                db: Session = Depends(get_db)):
    service = Service(db)
    return service.create_user(request)