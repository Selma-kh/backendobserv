from infrastructure.db.postgresDB.connect_postgres import SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from typing import Generator
from helpers.logger import get_logger

logger = get_logger("session-dependency")


def get_db_session() -> Generator[Session, None, None]:
    """
    Dependency that provides a SQLAlchemy session.
    Ensures the session is closed after the request lifecycle.
    Rolls back on SQLAlchemy errors.
    """
    db: Session = SessionLocal()
    try:
        logger.debug("Opened new database session")
        yield db

    except SQLAlchemyError as e:
        logger.error(f"SQLAlchemyError occurred: {e}")
        db.rollback()
        logger.debug("Session rolled back due to error")
        raise
        
    finally:
        db.close()
        logger.debug("Database session closed")
