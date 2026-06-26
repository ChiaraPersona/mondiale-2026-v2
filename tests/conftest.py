import pytest
from sqlmodel import Session, SQLModel, create_engine
from app.services.seed import seed_teams, seed_stadiums, seed_matches


@pytest.fixture(name="engine")
def engine_fixture():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        seed_teams(session)
        seed_stadiums(session)
        seed_matches(session)
    yield engine
    SQLModel.metadata.drop_all(engine)


@pytest.fixture(name="session")
def session_fixture(engine):
    with Session(engine) as session:
        yield session
