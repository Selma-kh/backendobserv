from datetime import datetime, timedelta, timezone
from typing import Optional
import jwt
from core.config.settings import settings


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token with an expiration time.

    Args:
        data (dict): The payload data to encode in the JWT token. Usually includes user identification info.
        expires_delta (Optional[timedelta]): Optional expiration duration for the token.
        If not provided, defaults to 15 minutes.

    Returns:
        str: The encoded JWT token as a string.

    Description:
        - Copies the input data to avoid mutation.
        - Adds an expiration claim ('exp') to the token payload.
        - Encodes the token using the secret key and algorithm specified in the settings.
    """
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )
