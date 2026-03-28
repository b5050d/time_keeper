"""
Written by: b5050d
3/8/2026

Session Database Access
"""

from time_keeper.get_session import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime


class Session(Base):
    __tablename__ = "sessions"

    session_id = Column(Integer, primary_key=True, autoincrement=True, unique=True)
    session_start_time = Column(DateTime, nullable=False)
    session_end_time = Column(DateTime, nullable=True)
    session_duration = Column(Integer, nullable=True)
    session_notes = Column(String, nullable=True)
    session_closed = Column(Integer, nullable=False, default=0)

    # Foreign key to project
    project_id = Column(Integer, ForeignKey("projects.project_id"), nullable=False)


class SessionRepository:
    def __init__(self, session):
        self.session = session

    def open_session(self, project_id: int):
        now = datetime.now()
        sesh = Session(
            session_start_time=now,
            session_end_time=None,
            session_duration=None,
            session_notes=None,
            session_closed=0,
            project_id=project_id,
        )
        self.session.add(sesh)
        self.session.commit()
        self.session.refresh(sesh)
        return sesh

    def close_session(self, session_id: int, notes: str = None):
        sesh = self.session.query(Session).filter_by(session_id=session_id).first()
        if sesh and sesh.session_closed == 0:
            now = datetime.now()

            session_time = int((now - sesh.session_start_time).total_seconds())
            session_hours = round(session_time / 3600, 2)

            sesh.session_end_time = now
            sesh.session_duration = session_hours
            sesh.session_notes = notes
            sesh.session_closed = 1
            self.session.commit()
        else:
            raise ValueError(
                f"Session with id {session_id} is already closed or does not exist."
            )
        return sesh

    def get_open_session(self, project_id: int):
        # Should get the open session for the given project_id
        return (
            self.session.query(Session)
            .filter_by(project_id=project_id, session_closed=0)
            .first()
        )

    def get_all_sessions_per_project_id(self, project_id: int):
        return self.session.query(Session).filter_by(project_id=project_id).all()

    def are_there_open_sessions(self):
        return self.session.query(Session).filter_by(session_closed=0).count() > 0

    def is_there_open_session(self, project_id: int):
        return (
            self.session.query(Session)
            .filter_by(project_id=project_id, session_closed=0)
            .count()
            > 0
        )

    def get_all_sessions(self, project_id: int):
        return self.session.query(Session).filter_by(project_id=project_id).all()
