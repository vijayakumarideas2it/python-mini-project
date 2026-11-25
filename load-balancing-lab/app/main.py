
import os
import socket

from fastapi import FastAPI

app = FastAPI()

SERVER_ID = os.getenv("SERVER_ID", "LOCAL-SERVER")


@app.get("/")
def home():
    return {
        "message": "Load Balancing Lab",
        "server": SERVER_ID,
        "hostname": socket.gethostname()
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "server": SERVER_ID
    }
