from pydantic import BaseModel, Field, ConfigDict, model_validator


class Location(BaseModel):
    id: str
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class StartingPoint(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class GenerateRouteRequest(BaseModel):
    starting_point: StartingPoint
    no_of_vehicle: int = Field(gt=0)
    delivery_location: list[Location] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_delivery_ids(self):
        ids = [location.id for location in self.delivery_location]

        if len(ids) != len(set(ids)):
            raise ValueError("Delivery location IDs must be unique")

        return self


class VehicleRoute(BaseModel):
    vehicle_id: int
    delivery_ids: list[str]
    route: list[Location]
    total_distance_km: float


class GenerateRouteResponse(BaseModel):
    total_vehicles: int
    total_deliveries: int
    total_distance_km: float
    vehicles: list[VehicleRoute]