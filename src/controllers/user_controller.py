import logging
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from services import user_services
from schemas.user_schema import UserModel, UserResponseModel
from helpers.logger import get_logger
from typing import Dict, Any, List

logger = get_logger("user-controller")


def dict_to_user_response(data: Dict[str, Any]) -> UserResponseModel:
    """
    Converts a dictionary representation of a user into a UserResponseModel.

    Args:
        data (Dict[str, Any]): Dictionary containing user data.

    Returns:
        UserResponseModel: Pydantic model with user response data.
    """
    return UserResponseModel(
        id=data["id"],
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data["email"],
        is_active=data.get("is_active", True),
        created_at=str(data.get("created_at", ""))
    )


def validate_user_input(user: UserModel) -> None:
    """
    Validates required fields and basic constraints on user input.

    Args:
        user (UserModel): The input user data to validate.

    Raises:
        HTTPException: If any required field is missing, password is too short, or email format is invalid.
    """
    if not all([user.first_name, user.last_name, user.email, user.password]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="All fields (first_name, last_name, email, password) are required"
        )
    if len(user.password) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be at least 8 characters long"
        )
    if "@" not in user.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )


async def list_users_controller(db_session: AsyncSession, items: int = 5) -> List[UserResponseModel]:
    """
    Retrieves a list of users from the database.

    Args:
        db_session (AsyncSession): Database session.
        items (int, optional): Number of users to retrieve. Defaults to 5.

    Returns:
        List[UserResponseModel]: List of user response models.

    Raises:
        HTTPException: For invalid `items` parameter or internal errors.
    """
    if items < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Items must be greater than 0",
        )

    try:
        return await user_services.list_users_service(db_session, items)

    except Exception as e:
        logger.exception("Failed to list users")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        ) from e


async def get_user_by_id_controller(db_session: AsyncSession, user_id: int) -> UserResponseModel:
    """
    Retrieves a user by their unique ID.

    Args:
        db_session (AsyncSession): Database session.
        user_id (int): The user ID.

    Returns:
        UserResponseModel: User response model.

    Raises:
        HTTPException: For invalid user ID, not found, or internal errors.
    """
    if user_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID must be positive",
        )

    try:
        user = await user_services.get_user_by_id_service(db_session, user_id)
        return dict_to_user_response(user)
        
    except Exception as e:
        logger.exception(f"Failed to get user by ID {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        ) from e


async def get_user_by_email_controller(db_session: AsyncSession, user_email: str) -> UserResponseModel:
    """
    Retrieves a user by their email address.

    Args:
        db_session (AsyncSession): Database session.
        user_email (str): The user's email address.

    Returns:
        UserResponseModel: User response model.

    Raises:
        HTTPException: For invalid email, not found, or internal errors.
    """
    if not user_email or "@" not in user_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Valid email is required",
        )

    try:
        user = await user_services.get_user_by_email_service(db_session, user_email)
        return dict_to_user_response(user)
    except Exception as e:
        logger.exception(f"Failed to get user by email: {user_email}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        ) from e


async def create_user_controller(db_session: AsyncSession, user: UserModel) -> UserResponseModel:
    """
    Creates a new user in the system.

    Args:
        db_session (AsyncSession): Database session.
        user (UserModel): User data to create.

    Returns:
        UserResponseModel: Created user data.

    Raises:
        HTTPException: For invalid input or creation failure.
    """
    validate_user_input(user)
    try:
        user_dict = await user_services.create_user_service(db_session, user.model_dump())
        return dict_to_user_response(user_dict)
    except Exception as e:
        logger.exception("Failed to create user")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        ) from e


async def update_user_controller(db_session: AsyncSession, user_id: int, user: UserModel) -> UserResponseModel:
    """
    Updates an existing user's data by ID.

    Args:
        db_session (AsyncSession): Database session.
        user_id (int): User ID to update.
        user (UserModel): New user data.

    Returns:
        UserResponseModel: Updated user data.

    Raises:
        HTTPException: For invalid input or update failure.
    """
    if user_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID must be positive",
        )
    validate_user_input(user)
    try:
        updated_user = await user_services.update_user_by_id_service(db_session, user_id, user.model_dump())
        return dict_to_user_response(updated_user)
    except Exception as e:
        logger.exception(f"Failed to update user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        ) from e


async def delete_user_controller(db_session: AsyncSession, user_id: int) -> bool:
    """
    Deletes a user by their ID.

    Args:
        db_session (AsyncSession): Database session.
        user_id (int): User ID to delete.

    Returns:
        bool: True if deletion was successful.

    Raises:
        HTTPException: For invalid ID, not found, or deletion failure.
    """
    if user_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID must be positive",
        )

    try:
        result = await user_services.delete_user_service(db_session, user_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found or already deleted",
            )
        return result
    except Exception as e:
        logger.exception(f"Failed to delete user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete user",
        ) from e
