from typing import Optional
from models.users_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import get_logger

logger = get_logger("insert-user-crud")

async def insert_user(user: User, session: AsyncSession) -> Optional[User]:
    """
    Insert a new user into the database.
    Pure data access - no business logic.

    Returns:
        The created User instance or None if insertion fails.
    """
    if user is None:
        logger.error("Cannot insert user: user parameter is None")
        raise ValueError("User parameter cannot be None")

    try:
        session.add(user)
        await session.flush()  # Flush to generate user.id without committing

        if user.id is None:
            logger.error("User insertion failed: no ID generated")
            await session.rollback()
            return None

        logger.info(f"User inserted successfully with ID: {user.id}")
        await session.commit()
        await session.refresh(user)
        return user

    except SQLAlchemyError as e:
        logger.error(f"Database error in insert_user: {e}", exc_info=True)
        try:
            await session.rollback()
        except Exception as rollback_error:
            logger.error(f"Failed to rollback after SQLAlchemyError: {rollback_error}", exc_info=True)
        return None

    except Exception as e:
        logger.error(f"Unexpected error in insert_user: {e}", exc_info=True)
        try:
            await session.rollback()
        except Exception as rollback_error:
            logger.error(f"Failed to rollback after generic exception: {rollback_error}", exc_info=True)
        return None
