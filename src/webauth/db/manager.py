"""Database manager for WebAuth."""

from sqlmodel import Session
from sqlmodel import SQLModel
from sqlmodel import create_engine
from sqlmodel import select
from sqlmodel import text

from webauth.db.models import Project
from webauth.db.models import ProjectMembership
from webauth.db.models import ProjectMembershipUpdate
from webauth.db.models import ProjectUpdate
from webauth.db.models import Role
from webauth.db.models import RoleUpdate
from webauth.db.models import User
from webauth.db.models import UserUpdate


class DataBaseManager:
    """Database manager for WebAuth."""

    def __init__(self, engine_url: str = "sqlite:///data.db"):
        """Initialize the database manager with the given engine URL."""
        self.engine = create_engine(engine_url, echo=True)
        self.DEFAULT_ROLES = ["admin", "editor", "guest"]

    def create_db_and_tables(self):
        """Create the database and tables if they do not exist."""
        SQLModel.metadata.create_all(self.engine)
        with self.engine.connect() as connection:
            connection.execute(text("PRAGMA foreign_keys=ON"))

    def verify_admin_registered(self) -> bool:
        """Check if the admin user is registered."""
        with Session(self.engine) as session:
            statement = select(User).where(User.admin.is_(True))
            admins = session.exec(statement).all()
            n_admins = len(admins)
        return n_admins > 0

    def create_user(self, user: User) -> User:
        """Create new user."""
        with Session(self.engine) as session:
            session.add(user)
            session.commit()
            session.refresh(user)
        return user

    def read_user(self, id: str) -> User | None:
        """Read user data."""
        with Session(self.engine) as session:
            statement = select(User).where(User.id == id)
            user = session.exec(statement).first()
        return user

    def update_user(self, id: str, new_user: UserUpdate) -> User | None:
        """Update user data."""
        try:
            with Session(self.engine) as session:
                statement = select(User).where(User.id == id)
                user = session.exec(statement).first()
                if user is None:
                    return None
                user_data = new_user.model_dump(
                    exclude_unset=True, exclude_none=True
                )
                user.sqlmodel_update(user_data)
                session.add(user)
                session.commit()
                session.refresh(user)
                return user
        except Exception:
            return None

    def delete_user(self, id: str) -> str:
        """Delete a user."""
        try:
            with Session(self.engine) as session:
                statement = select(User).where(User.id == id)
                user = session.exec(statement).first()
                if user is None:
                    return "User not found."
                session.delete(user)
                session.commit()
                return f"User {id} deleted successfully."
        except Exception:
            return "Failed to delete user."

    def create_role(self, role: Role) -> Role:
        """Create new role."""
        with Session(self.engine) as session:
            session.add(role)
            session.commit()
            session.refresh(role)
        return role

    def read_role(self, id: str) -> Role | None:
        """Read role data."""
        with Session(self.engine) as session:
            statement = select(Role).where(Role.id == id)
            role = session.exec(statement).first()
        return role

    def update_role(self, id: str, new_role: RoleUpdate) -> Role | None:
        """Update role data."""
        try:
            with Session(self.engine) as session:
                statement = select(Role).where(Role.id == id)
                role = session.exec(statement).first()
                if role is None:
                    return None
                role_data = new_role.model_dump(
                    exclude_unset=True, exclude_none=True
                )
                role.sqlmodel_update(role_data)
                session.add(role)
                session.commit()
                session.refresh(role)
                return role
        except Exception:
            return None

    def delete_role(self, id: str) -> str:
        """Delete a role."""
        try:
            with Session(self.engine) as session:
                statement = select(Role).where(Role.id == id)
                role = session.exec(statement).first()
                if role is None:
                    return "role not found."
                session.delete(role)
                session.commit()
                return f"role {id} deleted successfully."
        except Exception:
            return "Failed to delete role."

    def create_default_roles(self):
        """Create default roles if they do not exist."""
        with Session(self.engine) as session:
            for role_name in self.DEFAULT_ROLES:
                statement = select(Role).where(Role.name == role_name)
                existing_role = session.exec(statement).first()
                if existing_role is None:
                    self.create_role(Role(name=role_name))

    def create_project(self, project: Project) -> Project:
        """Create new project."""
        with Session(self.engine) as session:
            session.add(project)
            session.commit()
            session.refresh(project)
        return project

    def read_project(self, id: str) -> Project | None:
        """Read project data."""
        with Session(self.engine) as session:
            statement = select(Project).where(Project.id == id)
            project = session.exec(statement).first()
        return project

    def update_project(
        self, id: str, new_project: ProjectUpdate
    ) -> Project | None:
        """Update project data."""
        try:
            with Session(self.engine) as session:
                statement = select(Project).where(Project.id == id)
                project = session.exec(statement).first()
                if project is None:
                    return None
                project_data = new_project.model_dump(
                    exclude_unset=True, exclude_none=True
                )
                project.sqlmodel_update(project_data)
                session.add(project)
                session.commit()
                session.refresh(project)
                return project
        except Exception:
            return None

    def delete_project(self, id: str) -> str:
        """Delete a project."""
        try:
            with Session(self.engine) as session:
                statement = select(Project).where(Project.id == id)
                project = session.exec(statement).first()
                if project is None:
                    return "project not found."
                session.delete(project)
                session.commit()
                return f"project {id} deleted successfully."
        except Exception:
            return "Failed to delete project."

    def create_membership(
        self, membership: ProjectMembership
    ) -> ProjectMembership:
        """Create new membership."""
        with Session(self.engine) as session:
            session.add(membership)
            session.commit()
            session.refresh(membership)
        return membership

    def read_membership(self, id: str) -> ProjectMembership | None:
        """Read membership data."""
        with Session(self.engine) as session:
            statement = select(ProjectMembership).where(
                ProjectMembership.id == id
            )
            membership = session.exec(statement).first()
        return membership

    def update_membership(
        self, id: str, new_membership: ProjectMembershipUpdate
    ) -> ProjectMembership | None:
        """Update membership data."""
        try:
            with Session(self.engine) as session:
                statement = select(ProjectMembership).where(
                    ProjectMembership.id == id
                )
                membership = session.exec(statement).first()
                if membership is None:
                    return None
                membership_data = new_membership.model_dump(
                    exclude_unset=True, exclude_none=True
                )
                membership.sqlmodel_update(membership_data)
                session.add(membership)
                session.commit()
                session.refresh(membership)
                return membership
        except Exception:
            return None

    def delete_membership(self, id: str) -> str:
        """Delete a membership."""
        try:
            with Session(self.engine) as session:
                statement = select(ProjectMembership).where(
                    ProjectMembership.id == id
                )
                membership = session.exec(statement).first()
                if membership is None:
                    return "membership not found."
                session.delete(membership)
                session.commit()
                return f"membership {id} deleted successfully."
        except Exception:
            return "Failed to delete membership."
