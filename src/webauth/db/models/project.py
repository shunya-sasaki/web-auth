"""Project table model."""

from sqlmodel import Field
from sqlmodel import SQLModel


class ProjectBase(SQLModel):
    """Project base schema."""

    name: str | None = Field(min_length=4, max_length=128)


class Project(ProjectBase, table=True):
    """Project table schema."""

    id: int = Field(default=None, primary_key=True)


class ProjectUpdate(SQLModel):
    """Project update schema."""

    name: str | None = None
