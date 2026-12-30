from sqlalchemy.ext.asyncio import AsyncSession

from db.repositories import telemetry_repository
from schema.telemetry import (
    TelemetryCreate,
    TelemetrySchema,
    TelemetryResponse,
    ListTelemetryResponse,
)
from core.exceptions import TelemetryNotFoundException

class TelemetryService:
    async def create_telemetry(self, db: AsyncSession, request: TelemetryCreate) -> TelemetryResponse:
        telemetry = await telemetry_repository.create(db, request)
        await db.commit()
        return TelemetryResponse(
            success=True,
            message="Telemetry created successfully",
            data=TelemetrySchema.model_validate(telemetry)
        )

    async def get_telemetry_by_id(self, db: AsyncSession, telemetry_id: int) -> TelemetryResponse:
        telemetry = await telemetry_repository.get_by_id(db, telemetry_id)
        if not telemetry:
            raise TelemetryNotFoundException()

        return TelemetryResponse(
            success=True,
            message="Telemetry fetched successfully",
            data=TelemetrySchema.model_validate(telemetry)
        )

    async def get_telemetry_by_robot_id(self, db: AsyncSession, robot_id: str) -> ListTelemetryResponse:
        telemetry_list = await telemetry_repository.get_by_robot_id(db, robot_id)
        return ListTelemetryResponse(
            success=True,
            message="Telemetry fetched successfully",
            total=len(telemetry_list),
            data=[TelemetrySchema.model_validate(telemetry) for telemetry in telemetry_list]
        )

telemetry_service = TelemetryService()