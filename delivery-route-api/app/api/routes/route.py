from fastapi import APIRouter, HTTPException

from app.schemas.route_schema import (
    GenerateRouteRequest,
    GenerateRouteResponse
)
from app.services.route_optimizer import (
    generate_optimized_routes
)

router = APIRouter(
    prefix="/api/route",
    tags=["Route Optimization"]
)

@router.post(
    "/generate-optimized-route",
    response_model=GenerateRouteResponse
)
def generate_route(request: GenerateRouteRequest):
    try:
        result = generate_optimized_routes(request)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )