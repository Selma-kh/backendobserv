from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from core.config.settings import settings


# Configuration options for CORS middleware
CORS_OPTIONS = {
    "allow_origins": settings.CORS_ALLOWED_ORIGINS,
    "allow_credentials": settings.CORS_ALLOW_CREDENTIALS,
    "allow_methods": settings.CORS_ALLOWED_METHODS,
    "allow_headers": settings.CORS_ALLOWED_HEADERS,
}


def add_middlewares(app: FastAPI):
    """
    Applies middleware layers to the given FastAPI application instance.

    Middleware included:
    1. CORS Middleware:
        - Uses FastAPI's built-in CORSMiddleware to allow cross-origin requests.
        - Configured to accept all methods and headers from allowed origins.

    2. Custom Header Middleware:
        - Example of a custom HTTP middleware (function-based).
        - Executes after class-based middleware like CORS.
        - Can be extended to add logging, timing, or headers to the response.

    Args:
        app (FastAPI): The FastAPI application instance to which middleware will be added.
    """
    # Apply class-based CORS middleware
    app.add_middleware(CORSMiddleware, **CORS_OPTIONS)

    # Example of custom function-based middleware
    @app.middleware("http")
    async def custom_header_middleware(request: Request, call_next):
        # Uncomment to log incoming requests
        # print(f"📥 Incoming request: {request.method} {request.url}")
        response = await call_next(request)
        # Uncomment to log outgoing responses
        # print(f"📤 Outgoing response: {response.status_code}")
        # Example of setting a custom header
        # response.headers["X-Custom-Header"] = "MyCustomValue"
        return response
