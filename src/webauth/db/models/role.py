"""Role table model."""

from sqlmodel import Field
from sqlmodel import SQLModel


class RoleBase(SQLModel):
    """Role base schema."""

    name: str = Field(min_length=4, max_length=16, unique=True)


class Role(RoleBase, table=True):
    """Role table schema."""

    id: int = Field(default=None, primary_key=True)


class RoleUpdate(SQLModel):
    """Role update schema."""

    name: str | None = None
