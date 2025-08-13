"""Token data model for auth."""

from pydantic import BaseModel


class Token(BaseModel):
    """Data model for authentication token."""

    access_token: str
    token_type: str

class TokenData(BaseModel):
    """Data model for token data."""

    user_id: str
