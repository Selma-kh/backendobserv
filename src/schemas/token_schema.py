from pydantic import BaseModel


class TokenSchema(BaseModel):
    """
    Represents the structure of a JWT access token returned to the client.

    Attributes:
        access_token (str): The JWT access token string.
        token_type (str): The type of the token (typically "bearer").
    """

    access_token: str
    token_type: str
