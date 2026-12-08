# File: unit_of_work.py
from database import SessionLocal


class UnitOfWork:
    """Context manager untuk mengelola satu siklus transaksi SQLAlchemy secara ACID."""

    def __init__(self, session_factory=SessionLocal):
        self._session_factory = session_factory
        self.session = None

    def __enter__(self):
        self.session = self._session_factory()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if exc_type is not None:
                self.rollback()
        finally:
            if self.session is not None:
                self.session.close()
                self.session = None

    def commit(self):
        if self.session is not None:
            self.session.commit()

    def rollback(self):
        if self.session is not None:
            self.session.rollback()
