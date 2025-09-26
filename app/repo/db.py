from typing import Iterator

from sqlmodel import Session, SQLModel, create_engine

SQLITE_URL = "sqlite:///./app.db"

engine = create_engine(
    SQLITE_URL,
    echo=False,
    connect_args={"check_same_thread": False},
)


def create_db_and_tables() -> None:
    """Create database tables if they do not exist."""
    SQLModel.metadata.create_all(engine)
    with engine.begin() as connection:
        columns = {row[1] for row in connection.exec_driver_sql("PRAGMA table_info('item')")}
        if 'owner_id' not in columns:
            connection.exec_driver_sql("ALTER TABLE item ADD COLUMN owner_id INTEGER")


def get_session() -> Iterator[Session]:
    """Yield a database session for request scope."""
    with Session(engine) as session:
        yield session
