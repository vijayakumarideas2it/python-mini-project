from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .database_connection import engine
from .models import Base, User, Task
from .api.router import api_router
from .custom_exception import UserNotFoundException

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(api_router)

@app.exception_handler(UserNotFoundException)
async def user_not_found_exception_handler(request: Request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "message": str(exc)
        }
    )

@app.get("/")
def home():
    print("Hello world")
    return {
        "message": "Welcome to FASTAPI Sample"
    }