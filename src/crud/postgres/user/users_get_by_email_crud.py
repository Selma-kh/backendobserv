from models.users_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import get_logger
from typing import Optional

logger = get_logger("get-user-by-email-crud")

async def get_user_by_email(email: str, session: AsyncSession) -> Optional[User]:
    """
    Retrieve a user by their email address.
    Pure data access - no business logic.

    Args:
        email: The email address of the user to retrieve
        session: The database session to use

    Returns:
        The User instance if found, None if not found or if an error occurs.

    Raises:
        ValueError: If email is None/empty
    """
    if not email or not email.strip():
        logger.error("Cannot retrieve user: email parameter is None or empty")
        raise ValueError("Email parameter cannot be None or empty")

    try:
        normalized_email = email.strip().lower()
        result = await session.execute(
            select(User).where(User.email == normalized_email)
        )
        user = result.scalar_one_or_none()

        if user:
            logger.info(f"User with email '{normalized_email}' retrieved successfully (ID={user.id})")
        else:
            logger.info(f"No user found with email '{normalized_email}'")

        return user

    except SQLAlchemyError as e:
        logger.error(f"SQLAlchemy error retrieving user by email '{email}': {e}", exc_info=True)
        return None
    except Exception as e:
        logger.error(f"Unexpected error retrieving user by email '{email}': {e}", exc_info=True)
        return None
