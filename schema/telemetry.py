from datetime import datetime
from typing import List
from pydantic import BaseModel, Field, ConfigDict
from schema.response import Response

class TelemetryCreate(BaseModel):
    robot_id: str = Field(min_length=1, max_length=50)
    battery: float = Field(ge=0, le=100)
    x: float
    y: float

class TelemetrySchema(BaseModel):
    id: int
    robot_id: str
    battery: float
    x: float
    y: float
    recorded_at: datetime

    model_config = ConfigDict(from_attributes=True)

class TelemetryResponse(Response):
    data: TelemetrySchema

class ListTelemetryResponse(Response):
    total: int
    data: List[TelemetrySchema]