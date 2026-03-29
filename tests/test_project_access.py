"""
Written by: b5050d
3/8/2026

Test the project access module.
"""

import pytest
from time_keeper.get_session import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from time_keeper.project_access import (
    ProjectRepository,
)


@pytest.fixture
def session(tmp_path):
    db_path = tmp_path / "test.db"
    DATABASE_URL = f"sqlite:///{db_path}"
    engine = create_engine(DATABASE_URL)

    Base.metadata.create_all(engine)

    SessionLocal = sessionmaker(bind=engine)

    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def prorep(session):
    return ProjectRepository(session)


def test_create_project(prorep):
    project_name = "project1"
    project = prorep.create(project_name)
    assert project.project_id is not None


def test_get_project_by_id(prorep):
    # Check what happens when no project exists
    result = prorep.get_by_id(1)
    assert result is None

    # Check what happens when there are projects, but no matching project
    project = prorep.create("project2")
    result = prorep.get_by_id(2)
    assert result is None

    # Check what happens when there is a matching project
    result = prorep.get_by_id(project.project_id)
    assert result == project


def test_get_project_by_name(prorep):
    # Check what happens when no project exists
    result = prorep.get_by_name("project1")
    assert result is None

    # Check what happens when there are projects, but no matching project
    project = prorep.create("project2")
    result = prorep.get_by_name("project1")
    assert result is None

    # Check what happens when there is a matching project
    result = prorep.get_by_name("project2")
    assert result == project


def test_does_project_exist(prorep):
    # Check what happens when no project exists
    result = prorep.does_project_exist("project1")
    assert result is False

    # Check what happens when there are projects, but no matching project
    project = prorep.create("project2")
    result = prorep.does_project_exist("project1")
    assert result is False

    # Check what happens when there is a matching project
    result = prorep.does_project_exist(project.project_name)
    assert result is True


def test_delete_project(prorep):
    # Check what happens when no project exists
    prorep.delete_project(1)

    # Check what happens when there are projects, but no matching project
    project = prorep.create("project2")
    prorep.delete_project(2)

    # Check what happens when there is a matching project
    prorep.delete_project(project.project_id)
    result = prorep.get_by_id(project.project_id)
    assert result is None
