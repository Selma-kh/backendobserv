from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import Annotated, List
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordBearer
from controllers import user_controller
from schemas.user_schema import UserModel, UserResponseModel
from infrastructure.db.postgresDB import connect_postgres
from crud.postgres.session_dependency import get_db_session
from helpers.logger import get_logger

logger = get_logger("user-route")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

router = APIRouter()


@router.get(
    "/",
    response_model=List[UserResponseModel],
    summary="Fetch a list of registered users",
)
async def list_users(
    token: Annotated[str, Depends(oauth2_scheme)],
    db_session: AsyncSession = Depends(get_db_session),
    items: int = Query(5, ge=1, le=100, description="Number of users to fetch"),
):
    """
    Get a list of registered users, limited by `items`.
    Requires valid OAuth2 token.
    """
    logger.info("list_users: received request")
    try:
        users = await user_controller.list_users_controller(
            db_session=db_session,
            items=items
        )
        logger.info(f"list_users: fetched {len(users)} users successfully")
        return users

    except Exception as e:
        logger.error(f"list_users: error fetching users - {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error fetching users"
        )


@router.get(
    "/{user_id}",
    response_model=UserResponseModel,
    summary="Fetch a single user by their ID",
)
async def get_user_by_id(
    token: Annotated[str, Depends(oauth2_scheme)],
    user_id: int,
    db_session: AsyncSession = Depends(get_db_session),
):
    """
    Get a user by their ID.
    Requires valid OAuth2 token.
    """
    logger.info(f"get_user_by_id: received request for user_id={user_id}")
    if user_id <= 0:
        raise HTTPException(status_code=400, detail="user_id must be a positive integer")
    try:
        user = await user_controller.get_user_by_id_controller(
            db_session=db_session,
            user_id=user_id
        )
        if not user:
            logger.warning(f"get_user_by_id: user_id={user_id} not found")
            raise HTTPException(status_code=404, detail="User not found")

        logger.info(f"get_user_by_id: user_id={user_id} fetched successfully")
        return user

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"get_user_by_id: error fetching user_id={user_id} - {e}", exc_info=True)
        raise HTTPException(
            status_code=500, detail="Error fetching user"
        )


@router.get(
    "/email/{user_email}",
    response_model=UserResponseModel,
    summary="Fetch a single user by their email",
)
async def get_user_by_email(
    token: Annotated[str, Depends(oauth2_scheme)],
    user_email: str,
    db_session: AsyncSession = Depends(get_db_session),
):
    """
    Get a user by their email.
    Requires valid OAuth2 token.
    """
    logger.info(f"get_user_by_email: received request for email={user_email}")
    if not user_email or "@" not in user_email:
        raise HTTPException(status_code=400, detail="Invalid email address")

    try:
        user = await user_controller.get_user_by_email_controller(
            db_session=db_session,
            user_email=user_email
        )
        if not user:
            logger.warning(f"get_user_by_email: user with email={user_email} not found")
            raise HTTPException(status_code=404, detail="User not found")

        logger.info(f"get_user_by_email: user with email={user_email} fetched successfully")
        return user

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"get_user_by_email: error fetching email={user_email} - {e}", exc_info=True)
        raise HTTPException(
            status_code=500, detail="Error fetching user"
        )


@router.post(
    "/create",
    response_model=UserResponseModel,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
)
async def create_user(
    user: UserModel,
    db_session: AsyncSession = Depends(get_db_session),
):
    """
    Create a new user.
    """
    logger.info("create_user: received user creation request")
    try:
        created_user = await user_controller.create_user_controller(
            db_session=db_session,
            user=user
        )
        logger.info(f"create_user: user created successfully with id={created_user.id}")
        return created_user

    except Exception as e:
        logger.error(f"create_user: error creating user - {e}", exc_info=True)
        raise HTTPException(
            status_code=500, detail="Error creating user"
        )


@router.put(
    "/{user_id}/update",
    response_model=UserResponseModel,
    summary="Update user information",
)
async def update_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    user_id: int,
    user: UserModel,
    db_session: AsyncSession = Depends(get_db_session),
):
    """
    Update existing user information by user_id.
    Requires valid OAuth2 token.
    """
    logger.info(f"update_user: received update request for user_id={user_id}")
    if user_id <= 0:
        raise HTTPException(status_code=400, detail="user_id must be a positive integer")

    try:
        updated_user = await user_controller.update_user_controller(
            db_session=db_session,
            user_id=user_id,
            user=user
        )
        if not updated_user:
            logger.warning(f"update_user: user_id={user_id} not found for update")
            raise HTTPException(status_code=404, detail="User not found")

        logger.info(f"update_user: user_id={user_id} updated successfully")
        return updated_user

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"update_user: error updating user_id={user_id} - {e}", exc_info=True)
        raise HTTPException(
            status_code=500, detail="Error updating user"
        )


@router.delete(
    "/{user_id}/delete",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a user by their ID",
)
async def delete_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    user_id: int,
    db_session: AsyncSession = Depends(get_db_session),
):
    """
    Delete a user by user_id.
    Requires valid OAuth2 token.
    """
    logger.info(f"delete_user: received delete request for user_id={user_id}")
    if user_id <= 0:
        raise HTTPException(status_code=400, detail="user_id must be a positive integer")

    try:
        deleted = await user_controller.delete_user_controller(
            db_session=db_session,
            user_id=user_id
        )
        if not deleted:
            logger.warning(f"delete_user: user_id={user_id} not found for deletion")
            raise HTTPException(status_code=404, detail="User not found")

        logger.info(f"delete_user: user_id={user_id} deleted successfully")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"delete_user: error deleting user_id={user_id} - {e}", exc_info=True)
        raise HTTPException(
            status_code=500, detail="Error deleting user"
        )
