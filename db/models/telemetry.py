from datetime import datetime
from sqlalchemy import BigInteger, String, Float, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base

class Telemetry(Base):
    __tablename__ = "telemetry"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    robot_id: Mapped[str] = mapped_column(String(50), index=True)
    battery: Mapped[float] = mapped_column(Float)
    x: Mapped[float] = mapped_column(Float)
    y: Mapped[float] = mapped_column(Float)
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())