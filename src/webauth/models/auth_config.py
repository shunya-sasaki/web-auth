"""Auth config data model."""

import secrets
from typing import Literal

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field

from webauth.utils import FormatConverter


class AuthConfig(BaseModel):
    """Data model for authentication configuration."""

    model_config = ConfigDict(
        alias_generator=FormatConverter.snake_to_camel, populate_by_name=True
    )

    secret_key: str = Field(
        default_factory=lambda: secrets.token_hex(64),
        min_length=64,
        max_length=64,
    )
    algorithm: Literal["HS256", "HS384", "HS512"] = "HS256"
    access_token_expire_minutes: int = 30
