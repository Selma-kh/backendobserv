from typing import Annotated
from fastapi import Depends, APIRouter, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from helpers.logger import get_logger

from schemas.token_schema import TokenSchema
from infrastructure.db.postgresDB import connect_postgres
from controllers import token_controller

logger = get_logger("token-route")

router = APIRouter()


@router.post(
    "/",
    response_model=TokenSchema,
    summary="Authenticate user and generate JWT access token",
    status_code=status.HTTP_200_OK,
)
async def login_for_access_token(
    db: Annotated[AsyncSession, Depends(connect_postgres.check_db_connection_dependency)],
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> TokenSchema:
    """
    Authenticate user and generate JWT access token.

    Args:
        db: Async database session (injected by FastAPI dependency).
        form_data: OAuth2 form data containing username and password.

    Returns:
        TokenSchema: Access token and token type.

    Raises:
        HTTPException: 401 Unauthorized if credentials are invalid.
        HTTPException: 500 Internal Server Error for unexpected errors.
    """

    logger.info(f"login_for_access_token: authentication attempt for user '{form_data.username}'")

    try:
        token = await token_controller.login_for_access_token_controller(
            db_session=db, 
            form_data=form_data
        )

        logger.info(f"login_for_access_token: authentication successful for user '{form_data.username}'")
        return token

    except HTTPException as e:
        logger.warning(f"login_for_access_token: authentication failed for user '{form_data.username}': {e.detail}")
        raise e

    except Exception as e:
        logger.error(f"login_for_access_token: unexpected error during login for user '{form_data.username}': {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error during authentication"
        )
