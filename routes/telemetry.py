from fastapi import APIRouter, status

from core.database import DBSessionDep
from schema.telemetry import TelemetryCreate, TelemetryResponse, ListTelemetryResponse
from services.telemetry import telemetry_service

router = APIRouter()


@router.post("", response_model=TelemetryResponse, status_code=status.HTTP_201_CREATED)
async def create_telemetry(db: DBSessionDep, payload: TelemetryCreate):
    return await telemetry_service.create_telemetry(db, payload)

@router.get("/{telemetry_id}", response_model=TelemetryResponse, status_code=status.HTTP_200_OK)
async def get_telemetry(db: DBSessionDep, telemetry_id: int):
    return await telemetry_service.get_telemetry_by_id(db, telemetry_id)

@router.get("/robot/{robot_id}", response_model=ListTelemetryResponse, status_code=status.HTTP_200_OK)
async def get_telemetry_by_robot_id(db: DBSessionDep, robot_id: str):
    return await telemetry_service.get_telemetry_by_robot_id(db, robot_id)