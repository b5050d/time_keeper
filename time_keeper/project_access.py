"""
Written by: b5050d
3/8/2026

Project Access
"""

from time_keeper.get_session import Base
from sqlalchemy import Column, Integer, String


class Project(Base):
    __tablename__ = "projects"

    project_id = Column(Integer, primary_key=True, autoincrement=True, unique=True)
    project_name = Column(String, nullable=False)


class ProjectRepository:
    def __init__(self, session):
        self.session = session

    def create(self, project_name: str):
        pro = Project(project_name=project_name)
        self.session.add(pro)
        self.session.commit()
        return pro

    def get_by_id(self, project_id: int):
        """
        Get project by ID
        """
        return (
            self.session.query(Project).filter(Project.project_id == project_id).first()
        )

    def get_by_name(self, project_name: str):
        """
        Get project by name
        """
        return (
            self.session.query(Project)
            .filter(Project.project_name == project_name)
            .first()
        )

    def get_all(self):
        """
        Get all projects
        """
        return self.session.query(Project).order_by(Project.project_name).all()

    def does_project_exist(self, project_name: str):
        """
        Check if a project exists by name
        """
        return (
            self.session.query(Project)
            .filter(Project.project_name == project_name)
            .first()
            is not None
        )

    def delete_project(self, project_id: int):
        """
        Delete a project by ID
        """
        project = self.get_by_id(project_id)
        if project:
            self.session.delete(project)
            self.session.commit()
