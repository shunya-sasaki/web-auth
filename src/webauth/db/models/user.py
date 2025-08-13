"""User table model."""

from sqlmodel import Field
from sqlmodel import SQLModel


class UserBase(SQLModel):
    """User base schema."""

    name: str = Field(min_length=4, max_length=128)
    password: str = Field(min_length=64, max_length=64)
    mail: str = Field(min_length=4, max_length=64)
    admin: bool = Field(default=False)
    disabled: bool = Field(default=False)


class User(UserBase, table=True):
    """User table schema."""

    id: str = Field(min_length=4, max_length=16, primary_key=True)


class UserUpdate(SQLModel):
    """User update schema."""

    name: str | None = None
    password: str | None = None
    mail: str | None = None
    admin: bool | None = None
    disabled: bool | None = None
