# services/auth_service.py
from datetime import timedelta
from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from core.security import auth, token
from core.config.settings import settings
from sqlalchemy.ext.asyncio import AsyncSession
from helpers.logger import get_logger

logger = get_logger("auth-service")


async def login_for_access_token_service(
    db_session: AsyncSession, form_data: OAuth2PasswordRequestForm
) -> dict:
    """
    Authenticate a user and return a JWT access token.

    Args:
        db_session (AsyncSession): SQLAlchemy database session used to retrieve user credentials.
        form_data (OAuth2PasswordRequestForm): Login form containing the user's email (as username) and password.

    Returns:
        dict: A dictionary containing the access token and its type (e.g., {"access_token": "...", "token_type": "bearer"}).

    Raises:
        HTTPException:
            - 401 if authentication fails due to incorrect credentials.
        Exception: For unexpected internal errors during the authentication process (handled by global exception handler).
    """
    try:
        user = await auth.authenticate_user(
            db_session=db_session,
            email=form_data.username,
            plain_password=form_data.password,
        )
        if not user:
            logger.warning(f"Failed login attempt for email: {form_data.username}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        access_token = token.create_access_token(
            data={"sub": user.email},
            expires_delta=timedelta(minutes=int(settings.ACCESS_TOKEN_EXPIRE_MINUTES)),
        )

        logger.info(f"User {user.email} authenticated successfully")
        return {"access_token": access_token, "token_type": "bearer"}

    except HTTPException:
        raise  # Let FastAPI's exception system handle this normally
    except Exception as exc:
        logger.error(f"Authentication service error: {exc}", exc_info=True)
        raise Exception(f"Authentication service error: {exc}") from exc
