"""
Written by: b5050d
3/8/2026

Test the database access for the Session module.
"""

import pytest
from time_keeper.get_session import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from time_keeper.project_access import (
    ProjectRepository,
)
from time_keeper.session_access import (
    SessionRepository,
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



@pytest.fixture
def sesrep(session):
    return SessionRepository(session)


def test_open_session(prorep, sesrep):
    project = prorep.create("project1")
    session = sesrep.open_session(project.project_id)
    assert session.session_id is not None


def test_close_session(prorep, sesrep):
    project = prorep.create("project1")
    session = sesrep.open_session(project.project_id)
    assert session.session_id is not None

    sesrep.close_session(session.session_id)
    closed_session = sesrep.get_open_session(project.project_id)    
    assert closed_session is None


def test_close_session_fail(prorep, sesrep):
    project = prorep.create("project1")
    session = sesrep.open_session(project.project_id)
    assert session.session_id is not None

    sesrep.close_session(session.session_id)
    with pytest.raises(ValueError):
        sesrep.close_session(session.session_id)


def test_close_session_with_notes(prorep, sesrep):
    project = prorep.create("project1")
    session = sesrep.open_session(project.project_id)
    assert session.session_id is not None

    notes = "This is a test note."
    sesrep.close_session(session.session_id, notes=notes)
    closed_session = sesrep.get_open_session(project.project_id)    
    assert closed_session is None
    assert session.session_notes == notes


def test_are_there_open_sessions(prorep, sesrep):
    # Test when its completely empty
    result = sesrep.are_there_open_sessions()
    assert result is False

    # Test when one project exists but no sessions
    project1 = prorep.create("project1")
    result = sesrep.are_there_open_sessions()
    assert result is False

    # Test when there is an open session for one proj
    session = sesrep.open_session(project1.project_id)
    assert session.session_id is not None
    result = sesrep.are_there_open_sessions()
    assert result is True

    # Test when there is no open session for 1 proj and thats all
    sesrep.close_session(session.session_id)
    result = sesrep.are_there_open_sessions()
    assert result is False

    # Test when there are multiple projs and no open session
    project2 = prorep.create("project2")
    result = sesrep.are_there_open_sessions()
    assert result is False

    # Open a sesh for proj2 and check for it
    session = sesrep.open_session(project2.project_id)
    assert session.session_id is not None
    result = sesrep.are_there_open_sessions()
    assert result is True

def test_is_there_open_session_per_project(prorep, sesrep):
    # Assume that the project id was found
    proj1 = prorep.create("project1")
    proj2 = prorep.create("project2")

    # Test that there are no sessions at all
    result = sesrep.is_there_open_session(proj1.project_id)
    assert result is False
    result = sesrep.is_there_open_session(proj2.project_id)
    assert result is False

    # Open a session for proj1 and test
    session1 = sesrep.open_session(proj1.project_id)
    assert session1.session_id is not None
    result = sesrep.is_there_open_session(proj1.project_id)
    assert result is True

    # Test that proj2 still has no open session
    result = sesrep.is_there_open_session(proj2.project_id)
    assert result is False

    # Close the session for proj1 and test again
    sesrep.close_session(session1.session_id)
    result = sesrep.is_there_open_session(proj1.project_id)
    assert result is False

def test_get_all_sessions_per_project(prorep, sesrep):
    proj1 = prorep.create("project1")
    proj2 = prorep.create("project2")

    sesh1 = sesrep.open_session(proj1.project_id)
    sesrep.close_session(sesh1.session_id)
    sesh2 = sesrep.open_session(proj1.project_id)
    sesrep.close_session(sesh2.session_id)

    sessions_proj1 = sesrep.get_all_sessions(proj1.project_id)
    sessions_proj2 = sesrep.get_all_sessions(proj2.project_id)
    assert len(sessions_proj1) == 2
    assert len(sessions_proj2) == 0
    assert sessions_proj1[0].session_id == sesh1.session_id
    assert sessions_proj1[1].session_id == sesh2.session_id