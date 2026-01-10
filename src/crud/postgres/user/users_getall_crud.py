from models.users_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import get_logger
from typing import List

logger = get_logger("get-all-users-crud")

async def get_all_users(session: AsyncSession) -> List[User]:
    """
    Retrieve all users from the database.
    Pure data access - no business logic.

    Args:
        session: The database session to use.

    Returns:
        List of User instances, or an empty list if none are found or an error occurs.
    """

    try:
        #users = session.query(User).all()
        result = await session.execute(
            select(User)
        ) #execute fait la requete en mode asynchone 
        users = result.scalars().all() #extrait uniquement les objets User
        logger.info(f"Retrieved {len(users)} user(s) successfully")
        return users

    except SQLAlchemyError as e:
        logger.error(f"SQLAlchemy error in get_all_users: {e}", exc_info=True)
        return []

    except Exception as e:
        logger.error(f"Unexpected error in get_all_users: {e}", exc_info=True)
        return []
