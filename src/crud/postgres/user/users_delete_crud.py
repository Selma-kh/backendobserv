from models.users_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import get_logger

logger = get_logger("delete-user-by-id-crud")

async def delete_user_by_id(user_id: int, session: AsyncSession) -> bool:
    """
    Delete a user from the database by their ID.
    Pure data access - no business logic.

    Returns:
        True if the user was deleted, False if the user was not found or deletion failed.
    """

    if user_id is None:
        logger.error("Cannot delete user: user_id parameter is None")
        raise ValueError("User ID parameter cannot be None")

    if not isinstance(user_id, int) or user_id <= 0:
        logger.error(f"Invalid user_id: {user_id}")
        return False

    try:
        result = await session.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            logger.warning(f"User with ID {user_id} not found for deletion.")
            return False

        await session.delete(user)
        await session.commit()

        logger.info(f"User with ID {user_id} deleted successfully.")
        return True

    except SQLAlchemyError as e:
        logger.error(f"SQLAlchemy error deleting user {user_id}: {e}", exc_info=True)
        try:
            await session.rollback()
        except Exception as rollback_err:
            logger.error(f"Rollback failed after SQLAlchemyError: {rollback_err}", exc_info=True)
        return False

    except Exception as e:
        logger.error(f"Unexpected error deleting user {user_id}: {e}", exc_info=True)
        try:
            await session.rollback()
        except Exception as rollback_err:
            logger.error(f"Rollback failed after unexpected error: {rollback_err}", exc_info=True)
        return False
