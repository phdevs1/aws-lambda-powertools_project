# src/shared/db.py
from sqlalchemy import create_engine, NullPool
from sqlalchemy.orm import sessionmaker
from shared.config import get_settings
from contextlib import contextmanager


settings = get_settings()
engine = create_engine(settings.database_url, poolclass=NullPool, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine)


@contextmanager
def get_db():
    """
    Crea una sesión de base de datos y la cierra automáticamente
    al salir del bloque `with`.
    """
    db = SessionLocal()
    try:
        yield db
    except Exception:
        if db.is_active:
            db.rollback()
        raise
    finally:
        db.close()
