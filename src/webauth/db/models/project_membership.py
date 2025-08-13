"""Project membership model for the webauth database."""

from sqlmodel import Field
from sqlmodel import SQLModel


class ProjectMembershipBase(SQLModel):
    """Project membership base schema."""

    user_id: str = Field(foreign_key="user.id")
    project_id: int = Field(foreign_key="project.id")
    role_id: str = Field(foreign_key="role.id")


class ProjectMembership(ProjectMembershipBase, table=True):
    """Project membership table schema."""

    id: int = Field(default=None, primary_key=True)


class ProjectMembershipUpdate(SQLModel):
    """Project membership update schema."""

    role_id: str | None = None
