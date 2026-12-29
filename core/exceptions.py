from typing import Annotated, Any, Mapping

from annotated_doc import Doc
from fastapi import HTTPException, status


class InvalidAuthHeaderException(HTTPException):
    def __init__(self, detail: str = "Invalid auth header"):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)

class TelemetryNotFoundException(HTTPException):
    def __init__(self, detail: str = "Telemetry not found"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)