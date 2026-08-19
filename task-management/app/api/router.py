from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.service import Service
from app.dto.user_create import CreateUser
from app.dependencies import get_db

api_router = APIRouter()

@api_router.post("/api/user")
def create_user(request: CreateUser,
                db: Session = Depends(get_db)):
    service = Service(db)
    return service.create_user(request)

@api_router.get("/api/user")
def get_user(user_id,
             db: Session = Depends(get_db)):
    service = Service(db)
    return service.get_user_detail_by_id(user_id)

@api_router.put("/api/user")
def update_user(request: CreateUser,
                db: Session = Depends(get_db)):
    service = Service(db)
    return service.update_user(request)

@api_router.delete("/api/user")
def delete_user(user_id,
                db: Session = Depends(get_db)):
    service = Service(db)
    return service.delete_user(user_id)

@api_router.get("/api/user/list")
def get_all_user(db: Session = Depends(get_db)):
    service = Service(db)
    return service.get_all_user()


