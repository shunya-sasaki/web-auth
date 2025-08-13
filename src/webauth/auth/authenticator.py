"""Authenticator class for handling user authentication."""

import datetime
from logging import getLogger

import jwt
from passlib.context import CryptContext

from webauth.db import DataBaseManager
from webauth.db import User
from webauth.models import AuthConfig

logger = getLogger()


class Authenticator:
    """Authenticator class for handling user authentication."""

    def __init__(self, config: AuthConfig, dbm: DataBaseManager):
        """Initialize the Authenticator with config and database manager."""
        self.config = config
        self.dbm = dbm
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        self.secret_key = config.secret_key
        self.algorithm = config.algorithm
        self.access_token_expire_minutes = config.access_token_expire_minutes

    def verify_password(
        self, plain_password: str, hashed_password: str
    ) -> bool:
        """Verify a plain password against a hashed password."""
        return self.pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Get the hashed version of a password."""
        return self.pwd_context.hash(password)

    def authenticate_user(self, user_id: str, password: str) -> User | None:
        """Authenticate a user by username and password."""
        user = self.dbm.read_user(user_id)
        if not user:
            logger.warning(f"User {user_id} not found.")
            return None
        if not self.verify_password(password, user.password):
            logger.warning(f"Password mismatch for user {user_id}.")
            return None
        return user

    def create_access_token(
        self, user: User, expires_delta: datetime.timedelta | None = None
    ):
        """Create an access token for a user."""
        to_encode = user.model_dump()
        if expires_delta:
            expire = (
                datetime.datetime.now(datetime.timezone.utc) + expires_delta
            )
        else:
            expire = datetime.datetime.now(
                datetime.timezone.utc
            ) + datetime.timedelta(minutes=15)

        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(
            to_encode, self.secret_key, algorithm=self.algorithm
        )
        return encoded_jwt

    def verify_token(self, token: str) -> bool:
        """Verify a token is valid."""
        try:
            payload = jwt.decode(
                jwt=token, key=self.secret_key, algorithms=[self.algorithm]
            )
            logger.debug("Successfully verified token: %s", payload)
            user_id = payload.get("id")
            logger.debug(user_id)
            if not user_id or (not self.dbm.read_user(id=user_id)):
                logger.error("User ID not found in token or database.")
                return False
            return True
        except jwt.InvalidTokenError:
            logger.error("Invalid token.")
            return False
