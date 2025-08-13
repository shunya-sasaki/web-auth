"""Data models for webauth."""

from webauth.models.app_config import AppConfig
from webauth.models.auth_config import AuthConfig
from webauth.models.token import Token
from webauth.models.token import TokenData

__all__ = ["AppConfig", "AuthConfig", "Token", "TokenData"]
