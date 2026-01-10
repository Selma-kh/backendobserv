from schemas.user_schema import UserModel
from crud.postgres.crud_functions import get_user_by_email
from core.security.password_hasher import verify_password
from sqlalchemy.orm import Session


def authenticate_user(
    db_session: Session, email: str, plain_password: str
) -> UserModel | None:
    """
    Authenticate a user by verifying their email and password.

    Args:
        db_session (Session): The database session used to query user data.
        email (str): The email address used to identify the user.
        plain_password (str): The raw password input provided by the user.

    Returns:
        UserModel | None: Returns the user object if authentication is successful;
                          returns None if authentication fails (user not found or password mismatch).

    Logic:
        - Retrieves the user from the database by email.
        - Verifies the provided plain password against the stored hashed password.
    """
    user = get_user_by_email(email=email, session=db_session)
    if not user:
        return None
    if not verify_password(plain_password, user.password):
        return None
    return user
