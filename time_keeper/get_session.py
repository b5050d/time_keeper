"""
Written by: b5050d
3/8/2026

This module is responsible for getting a session from the database.
"""

import os
from contextlib import contextmanager

FAKE_PATH = "/home/b5050d/Workspace/procedures/scratch/fake"

db_path = os.path.join(FAKE_PATH, "test.db")
DATABASE_URL = f"sqlite:///{db_path}"

# db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# These need to live for the life of the application for
# some fucking reason.
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

from sqlalchemy.orm import declarative_base

Base = declarative_base()


@contextmanager
def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
