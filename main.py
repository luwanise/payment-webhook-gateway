from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from core.logging import setup_application_logging
from core.middleware import setup_exception_handlers
from routes import health, telemetry


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_application_logging()
    # Start services
    yield
    # Cleanup services


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    docs_url="/docs",
    lifespan=lifespan,
)

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

setup_exception_handlers(app)

# Routes
app.include_router(health, prefix="/health", tags=["Health"])
app.include_router(telemetry, prefix="/telemetry", tags=["Telemetry"])