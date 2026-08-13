from fastapi import FastAPI

from .database_connection import engine
from .models import Base, User, Task

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    print("Hello world")
    return {
        "message": "Welcome to FASTAPI Sample"
    }