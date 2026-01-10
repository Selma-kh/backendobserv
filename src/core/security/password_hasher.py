from passlib.context import CryptContext
from passlib.exc import UnknownHashError

# Configure password hashing context with bcrypt as the hashing scheme
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies whether a plain-text password matches the given hashed password.

    Args:
        plain_password (str): The raw password entered by the user.
        hashed_password (str): The hashed password stored in the database.

    Returns:
        bool: True if the password matches, False otherwise.
    """
    try:
        return pwd_context.verify(plain_password, hashed_password)
    except (ValueError, TypeError, UnknownHashError) as e:
        print(f"[Password Verify Error] {e}")  # Replace with logging in production
        return False


def get_password_hash(password: str) -> str:
    """
    Hashes a plain-text password using bcrypt.

    Args:
        password (str): The raw password to be hashed.

    Returns:
        str: The resulting bcrypt-hashed password string.

    Raises:
        ValueError: If the password cannot be hashed.
    """
    try:
        return pwd_context.hash(password)
    except (ValueError, TypeError) as e:
        print(f"[Password Hashing Error] {e}")  # Replace with logging in production
        raise ValueError("Failed to hash password securely")
