from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from schema.telemetry import TelemetryCreate
from db.models import Telemetry

class TelemetryRepository:
    async def create(self, db: AsyncSession, data: TelemetryCreate) -> Telemetry:
        telemetry = Telemetry(
            robot_id=data.robot_id,
            battery=data.battery,
            x=data.x,
            y=data.y,
        )
        db.add(telemetry)
        await db.flush()
        return telemetry

    async def get_by_id(self, db: AsyncSession, id: int) -> Optional[Telemetry]:
        return await db.get(Telemetry, id)

telemetry_repository = TelemetryRepository()