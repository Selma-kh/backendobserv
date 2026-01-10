from pydantic import BaseModel, ConfigDict
from datetime import datetime


class UserModel(BaseModel):
    """
    Represents a user in the system.

    Attributes:
        first_name (str): The user's first name.
        last_name (str): The user's last name.
        email (str): The user's email address.
        password (str): The user's plain-text password (to be hashed before storing).
    """

    first_name: str
    last_name: str
    email: str
    password: str


class UserResponseModel(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    is_active: bool
    created_at: datetime

    # ? this allows us to convert from one type to UserResponseModel
    # ? exp usage: UserResponseModel.model_validate(fetchedUser)
    # ? the fetchedUser of type UserModel will be converted to UserResponseModel
    model_config = ConfigDict(from_attributes=True)
