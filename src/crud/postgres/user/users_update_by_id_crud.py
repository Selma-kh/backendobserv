from typing import Any, Dict, Optional
from models.users_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from helpers.logger import get_logger
from sqlalchemy.exc import SQLAlchemyError

logger = get_logger("user-update-by-id-crud")

async def update_user_by_id(
    user_id: int,
    new_user_data: Dict[str, Any],
    session: AsyncSession
) -> Optional[User]:
    """
    Update a user's information by their ID.
    Pure data access - no business logic.

    Args:
        user_id: The ID of the user to update
        new_user_data: A dictionary with the new user data
        session: The database session to use

    Returns:
        The updated User instance if successful, None otherwise.

    Raises:
        ValueError: If inputs are invalid
    """

    if user_id is None:
        logger.error("Cannot update user: user_id is None")
        raise ValueError("User ID cannot be None")

    if not isinstance(new_user_data, dict) or not new_user_data:
        logger.error("Cannot update user: new_user_data must be a non-empty dictionary")
        raise ValueError("new_user_data must be a non-empty dictionary")

    try:
        if not isinstance(user_id, int) or user_id <= 0:
            logger.error(f"Invalid user_id: {user_id}")
            return None

        result = await session.execute(
            select(User).where(User.id == user_id)
        )
        db_user = result.scalar_one_or_none()
        
        if not db_user:
            logger.warning(f"User with ID {user_id} not found")
            return None

        for field in ["first_name", "last_name", "email", "password"]:
            if field in new_user_data:
                setattr(db_user, field, new_user_data[field])

        await session.flush()

        # Double-check if the user is still accessible
        result = await session.execute(
            select(User).where(User.id == user_id)
        )
        updated_user = result.scalar_one_or_none()
        
        if updated_user is None:
            logger.error(f"User with ID {user_id} disappeared after update flush")
            await session.rollback()
            return None

        await session.commit()
        await session.refresh(db_user)

        logger.info(f"User with ID {user_id} updated successfully")
        return db_user

    except SQLAlchemyError as e:
        await session.rollback()
        logger.error(f"SQLAlchemy error updating user {user_id}: {e}", exc_info=True)
        return None

    except Exception as e:
        await session.rollback()
        logger.error(f"Unexpected error updating user {user_id}: {e}", exc_info=True)
        return None
