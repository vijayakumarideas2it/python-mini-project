from fastapi import FastAPI

from .database_connection import engine
from .models import Base, User, Task
from .api.router import api_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(api_router)

@app.get("/")
def home():
    print("Hello world")
    return {
        "message": "Welcome to FASTAPI Sample"
    }