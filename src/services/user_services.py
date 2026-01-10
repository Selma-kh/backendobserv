import logging
from crud.postgres import crud_functions
from passlib.context import CryptContext
from models.users_model import User
from core.security import password_hasher
from sqlalchemy.ext.asyncio import AsyncSession
from helpers.logger import get_logger
from typing import Dict, List, Any
from schemas.user_schema import UserResponseModel


logger = get_logger("user-service")


def normalize_email(email: str) -> str:
    return email.strip().lower()


def user_to_dict(user: User) -> Dict[str, Any]:
    """Convert User model instance to dictionary"""
    return {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "password": user.password,
        "created_at": user.created_at.isoformat(),        
    }


async def list_users_service(db_session: AsyncSession, items: int = 5) -> List[UserResponseModel]:
    try:
        users = await crud_functions.get_all_users(session=db_session)

        if not users:
            return []

        users = users[:items]
        return [
            UserResponseModel.model_validate(user)
            for user in users
        ]

    except Exception as exc:
        logger.error(f"list_users_service error: {exc}")
        raise Exception("Business logic error while processing users") from exc


async def get_user_by_id_service(db_session: AsyncSession, user_id: int) -> Dict[str, Any]:
    try:
        user = await crud_functions.get_user_by_id(user_id, session=db_session)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")

        return user_to_dict(user)

    except ValueError:
        raise
    except Exception as exc:
        logger.error(f"get_user_by_id_service error: {exc}", exc_info=True)
        raise Exception("Business logic error while fetching user by ID") from exc


async def get_user_by_email_service(db_session: AsyncSession, email: str) -> Dict[str, Any]:
    try:
        normalized_email = normalize_email(email)
        user = await crud_functions.get_user_by_email(normalized_email, session=db_session)
        if not user:
            raise ValueError(f"User with email {email} not found")

        return user_to_dict(user)

    except ValueError:
        raise
    except Exception as exc:
        logger.error(f"get_user_by_email_service error: {exc}", exc_info=True)
        raise Exception("Business logic error while fetching user by email") from exc


async def create_user_service(db_session: AsyncSession, user_data: Dict[str, Any]) -> Dict[str, Any]:

    try:
        normalized_email = normalize_email(user_data["email"])
        existing_user = await crud_functions.get_user_by_email(normalized_email, session=db_session)

        if existing_user:
            raise ValueError("A user with that email is already registered")

        hashed_password = password_hasher.pwd_context.hash(user_data["password"])

        new_user = User(
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            email=normalized_email,
            password=hashed_password,
            is_active=True,
            is_verified=False,
        )

        created_user = await crud_functions.insert_user(user=new_user, session=db_session)
        if not created_user:
            raise Exception("Failed to create user in database")

        return user_to_dict(created_user)

    except ValueError:
        raise
    except Exception as exc:
        logger.error(f"create_user_service error: {exc}", exc_info=True)
        raise Exception(f"Business logic error during user creation {exc}") from exc



async def update_user_by_id_service(
    db_session: AsyncSession, user_id: int, new_user_data: Dict[str, Any]
) -> Dict[str, Any]:
    try:
        existing_user = await crud_functions.get_user_by_id(user_id, session=db_session)
        if not existing_user:
            raise ValueError(f"User with ID {user_id} not found")

        normalized_email = normalize_email(new_user_data["email"])
        if normalized_email != existing_user.email.lower():
            email_user = await crud_functions.get_user_by_email(normalized_email, session=db_session)
            if email_user and email_user.id != user_id:
                raise ValueError("Email is already taken by another user")

        hashed_password = password_hasher.get_password_hash(new_user_data["password"])

        updated_data = {
            "first_name": new_user_data["first_name"],
            "last_name": new_user_data["last_name"],
            "email": normalized_email,
            "password": hashed_password
        }

        updated_user = await crud_functions.update_user_by_id(
            user_id=user_id,
            new_user_data=updated_data,
            session=db_session
        )

        if not updated_user:
            raise Exception("Failed to update user in database")

        return user_to_dict(updated_user)

    except ValueError:
        raise
    except Exception as exc:
        logger.error(f"update_user_by_id_service error: {exc}", exc_info=True)
        raise Exception("Business logic error while updating user") from exc


async def delete_user_service(db_session: AsyncSession, user_id: int) -> bool:
    try:
        existing_user = await crud_functions.get_user_by_id(user_id, session=db_session)
        if not existing_user:
            raise ValueError(f"User with ID {user_id} not found")

        success = await crud_functions.delete_user_by_id(user_id=user_id, session=db_session)
        if not success:
            raise Exception("Failed to delete user from database")

        return True

    except ValueError:
        raise
    except Exception as exc:
        logger.error(f"delete_user_service error: {exc}", exc_info=True)
        raise Exception("Business logic error during user deletion") from exc
