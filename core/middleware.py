from fastapi import FastAPI, Request, status
from fastapi.exceptions import HTTPException, RequestValidationError
from fastapi.responses import JSONResponse
from httpx import HTTPStatusError, RequestError

from core.config import settings
from core.logging import app_logger

logger = app_logger.get_logger()


async def handle_http_exception(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, HTTPException):
        raise exc
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": False, "message": exc.detail, "path": request.url.path},
    )


async def handle_httpx_error(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, HTTPStatusError):
        raise exc

    upstream_url = str(exc.request.url) if exc.request else "unknown"
    upstream_status = exc.response.status_code

    try:
        error_data = exc.response.json()
        message = error_data.get("message") or error_data.get("detail") or str(exc)
    except ValueError:
        message = str(exc)

    # Remap upstream 5xx to 502 so we don't leak them as our own 500s
    status_code = upstream_status
    if 500 <= upstream_status <= 599:
        status_code = 502
        logger.error(
            f"Upstream API error: {upstream_status} from {upstream_url} | "
            f"Message: {message}"
        )

    return JSONResponse(
        status_code=status_code,
        content={"status": False, "message": message, "path": request.url.path},
    )


async def handle_connection_error(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, RequestError):
        raise exc

    upstream_url = str(exc.request.url) if getattr(exc, "request", None) else "unknown"
    logger.error(f"Connection error when calling {upstream_url}: {str(exc)}")

    return JSONResponse(
        status_code=503,
        content={
            "status": False,
            "message": f"{settings.APP_NAME} Service unavailable",
            "path": request.url.path,
        },
    )


async def handle_validation_error(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, RequestValidationError):
        raise exc
    logger.error(f"Validation error: {exc.errors()}")

    first_error = exc.errors()[0]
    field = ".".join(str(loc) for loc in first_error["loc"] if loc != "body")
    main_message = f"Validation error for '{field}': {first_error['msg']}"

    errors = []
    for error in exc.errors():
        field = ".".join(str(loc) for loc in error["loc"] if loc != "body")
        errors.append({"field": field, "message": error["msg"], "type": error["type"]})

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "status": False,
            "message": main_message,
            "errors": errors,
            "path": request.url.path,
        },
    )


async def handle_general_exception(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("Unhandled exception occurred", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "status": False,
            "message": "Internal server error",
            "path": request.url.path,
        },
    )


def setup_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(HTTPException, handle_http_exception)
    app.add_exception_handler(HTTPStatusError, handle_httpx_error)
    app.add_exception_handler(RequestError, handle_connection_error)
    app.add_exception_handler(RequestValidationError, handle_validation_error)
    app.add_exception_handler(Exception, handle_general_exception)
