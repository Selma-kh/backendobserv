from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from datetime import datetime
from infrastructure.db.postgresDB import connect_postgres
from helpers.logger import get_logger

router = APIRouter()

logger = get_logger("health-check")

@router.get("/server", summary="Check server health", status_code=status.HTTP_200_OK)
def get_server_health() -> dict:
    """
    Health check endpoint to verify the server is running.

    Returns:
        JSON object with current UTC time and server status.
    """
    current_time = datetime.utcnow()
    logger.info("Health check OK - server is alive.")
    return {
        "time": current_time.isoformat() + "Z",
        "server_status": "Server is running smoothly 🔥"
    }


@router.get("/postgres", summary="Check postgres database connectivity", status_code=status.HTTP_200_OK)
def check_database_connection() -> dict:
    """
    Check if the database connection is properly initialized.

    Returns:
        JSON object with current UTC time and DB status.

    Raises:
        HTTPException: If the DB session or engine is uninitialized.
    """
    if connect_postgres.SessionLocal is None or connect_postgres.engine is None:
        logger.error("Database session or engine is not initialized.")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database session or engine is not initialized."
        )

    logger.info("Health check OK - database is connected.")
    return {
        "time": datetime.utcnow().isoformat() + "Z",
        "database_status": "Database is connected successfully 🔥"
    }
