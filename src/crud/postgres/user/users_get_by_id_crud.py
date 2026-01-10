from models.users_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import get_logger
from typing import Optional

logger = get_logger("get-user-by-id-crud")

async def get_user_by_id(user_id: int, session: AsyncSession) -> Optional[User]:
    """
    Retrieve a user by their ID.
    Pure data access - no business logic.

    Args:
        user_id: The ID of the user to retrieve.
        session: The database session to use.

    Returns:
        The User instance if found, None otherwise.

    Raises:
        ValueError: If user_id is invalid.
    """

    if user_id is None:
        logger.error("Cannot retrieve user: user_id is None")
        raise ValueError("User ID cannot be None")

    if not isinstance(user_id, int) or user_id <= 0:
        logger.error(f"Invalid user_id: {user_id}")
        return None

    try:
        result = await session.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()

        if user:
            logger.info(f"User with ID {user_id} retrieved successfully")
        else:
            logger.info(f"No user found with ID {user_id}")

        return user

    except SQLAlchemyError as e:
        logger.error(f"SQLAlchemy error retrieving user with ID {user_id}: {e}", exc_info=True)
        return None

    except Exception as e:
        logger.error(f"Unexpected error retrieving user with ID {user_id}: {e}", exc_info=True)
        return None
