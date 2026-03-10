"""
Written by: b5050d
3/8/2026

This module is responsible for getting a session from the database.
"""

import os
from contextlib import contextmanager

DB_DIR = os.path.expanduser("~/.local/share/time_keeper")
os.makedirs(DB_DIR, exist_ok=True)

db_path = os.path.join(DB_DIR, "time_keeper.db")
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
    Base.metadata.create_all(engine)
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
