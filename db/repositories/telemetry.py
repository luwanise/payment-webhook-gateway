from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Sequence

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

    async def get_by_robot_id(self, db: AsyncSession, robot_id: str) -> Sequence[Telemetry]:
        query = select(Telemetry).where(Telemetry.robot_id == robot_id)
        result = await db.execute(query)
        return result.scalars().all()

telemetry_repository = TelemetryRepository()