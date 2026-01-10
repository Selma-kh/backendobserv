from fastapi import FastAPI, HTTPException, Request
from routes.v1.v1_routes import router as all_routers
from core.middleware.middleware import add_middlewares
from core.exceptions.exceptions import http_exception_handler, generic_exception_handler
from core.tracing.telemetry import setup_telemetry
from core.metrics.metrics import requests_counter
from core.config.settings import settings
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup and shutdown events."""
    # Startup
    print("🚀 Starting up FastAPI application...")
    yield
    # Shutdown
    print("🛑 Shutting down FastAPI application...")


app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version=settings.PROJECT_VERSION,
    lifespan=lifespan
)

# Setup OpenTelemetry tracing
setup_telemetry(app)

app.include_router(all_routers)  # import all routers
add_middlewares(
    app
)  # pass the fastapi app instance to add_middlewares to apply the middlewares

@app.middleware("http")
async def count_requests(request: Request, call_next):
    response = await call_next(request)
    requests_counter.add(1)
    return response

# Register global exception handlers
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)
