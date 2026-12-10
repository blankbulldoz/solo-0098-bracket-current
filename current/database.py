import sqlite3
from contextlib import closing, contextmanager

from .config import DB_FILE


def connect():
    db = sqlite3.connect(DB_FILE, timeout=3, isolation_level=None)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.execute('PRAGMA synchronous=FULL')
    return db


@contextmanager
def transaction(write=False):
    with closing(connect()) as db:
        db.execute('BEGIN IMMEDIATE' if write else 'BEGIN')
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise


def bootstrap(script):
    with closing(connect()) as db:
        db.execute('PRAGMA journal_mode=WAL')
        db.executescript(script)
