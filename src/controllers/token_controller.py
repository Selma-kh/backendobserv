from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from schemas.token_schema import TokenSchema
from services import token_services
from helpers.logger import get_logger

logger = get_logger("token-controller")


async def login_for_access_token_controller(
    db_session: AsyncSession,
    form_data: OAuth2PasswordRequestForm,
) -> TokenSchema:
    """
    Authenticates the user and returns a JWT token.
    """
    email = form_data.username
    password = form_data.password

    if not email or not password:
        logger.warning("login_for_access_token_controller: Missing email or password in login form")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email and password must be provided",
        )

    logger.info(f"login_for_access_token_controller: Login attempt for: {email}")

    try:
        token_data = await token_services.login_for_access_token_service(
            db_session=db_session,
            form_data=form_data,
        )

        if not all(k in token_data for k in ("access_token", "token_type")):
            logger.error("login_for_access_token_controller: Invalid token structure returned from service")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal token generation error",
            )

        logger.info(f"login_for_access_token_controller: Token generated successfully for: {email}")
        return TokenSchema(**token_data)

    except HTTPException as e:
        logger.warning(f"login_for_access_token_controller: Authentication failed for {email}: {e.detail}")
        raise

    except Exception as e:
        logger.error(f"login_for_access_token_controller: Unexpected error during login for {email}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        ) from e
