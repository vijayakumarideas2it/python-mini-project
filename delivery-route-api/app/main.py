from fastapi import FastAPI

from app.api.routes.route import router as route_router

app = FastAPI(
    title="Delivery Route Optimization API",
    description="Multi-vehicle delivery route optimization",
    version="1.0.0"
)

app.include_router(route_router)

@app.get("/")
def root():
    return {
        "message": "Delivery Route Optimization API is running"
    }