from fastapi import APIRouter

from core.config import settings
from schema.response import Response


class HealthCheckResponse(Response):
    service: str


router = APIRouter()


@router.get("", response_model=HealthCheckResponse)
async def health_check():
    return HealthCheckResponse(success=True, message="Healthy", service=settings.APP_NAME)
