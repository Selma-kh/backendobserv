import sys
import os

# Add src to path so you can import from there
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
from core.config.settings import settings


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=int(settings.INTERNAL_BACKEND_PORT),
        # reload=True if settings.DEBUG else False,
    )
