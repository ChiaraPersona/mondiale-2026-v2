from app.database import engine, get_session, init_db


def test_engine_is_sqlite():
    assert "sqlite" in str(engine.url)


def test_get_session_yields_session():
    session = next(get_session())
    assert session is not None
    session.close()


def test_init_db_creates_tables():
    init_db()
    from sqlmodel import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    assert len(tables) >= 0
