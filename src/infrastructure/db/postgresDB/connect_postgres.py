from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from dotenv import load_dotenv
import os
from helpers.logger import get_logger
from typing import AsyncGenerator, Optional

logger = get_logger("db-setup")

# Load environment variables
load_dotenv()

USER = os.getenv("POSTGRES_USER", "amperon")
PASSWORD = os.getenv("POSTGRES_PASSWORD", "mypassword")
HOST = os.getenv("POSTGRES_HOST", "0.0.0.0")
PORT = os.getenv("INTERNAL_POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "mydatabase")
DB_DIALECT = os.getenv("POSTGRES_DB_DIALECT", "postgresql+asyncpg")

# Validate environment variables
required_vars = {
    "POSTGRES_USER": USER,
    "POSTGRES_PASSWORD": PASSWORD,
    "POSTGRES_HOST": HOST,
    "POSTGRES_PORT": PORT,
    "POSTGRES_DB": DB_NAME,
    "POSTGRES_DB_DIALECT": DB_DIALECT
}
missing_vars = [var for var, val in required_vars.items() if not val]
if missing_vars:
    raise ValueError(
        f"Missing required environment variables: {', '.join(missing_vars)}. "
        "Please ensure all database configuration variables are set."
    )

# Construct DB URL
DATABASE_URL = f"{DB_DIALECT}://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB_NAME}"


async_engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_recycle=1800,
    connect_args={
        "connect_timeout": 10,
        "application_name": "backend-api"
    }
)


# session factory
#SessionLocal = sessionmaker(bind=engine)

AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

logger.info("Database connection configured successfully")

async def get_db_session() -> AsyncSession:
    if AsyncSessionLocal is None:
        logger.error("AsyncSessionLocal is not initialized.")
        raise RuntimeError("Async database session factory is not initialized.")
    return AsyncSessionLocal()


async def check_db_connection_dependency() -> AsyncGenerator[AsyncSession, None]:
    if AsyncSessionLocal is None:
        logger.error("AsyncSessionLocal is not initialized.")
        raise RuntimeError("Async database session factory is not initialized.")

    async with AsyncSessionLocal() as session:
        try:
            logger.debug("Async DB session created successfully")
            yield session
        except Exception as e:
            logger.error(f"Async DB session error: {e}", exc_info=True)
            raise
        finally:
            logger.debug("Async DB session closed")

