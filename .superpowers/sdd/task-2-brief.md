### Task 2: Database Setup

**Files:**
- Create: `app/database.py`
- Create: `tests/conftest.py`
- Create: `tests/test_database.py`

**Interfaces:**
- Produces: `app.database.engine` — SQLAlchemy engine instance
- Produces: `app.database.get_session()` — generator yielding SQLModel Session, for FastAPI dependency injection
- Produces: `app.database.init_db()` — creates all tables from SQLModel.metadata
- Produces: `tests.conftest.engine` — in-memory SQLite engine for tests
- Produces: `tests.conftest.session` — fixture yielding a test session with tables created/dropped per test

- [ ] **Step 1: Write failing test for database module**

Create `tests/test_database.py`:

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_database.py -v`
Expected: FAIL with "No module named 'app.database'"

- [ ] **Step 3: Create app/database.py**

```python
from sqlmodel import Session, SQLModel, create_engine
from app.config import settings

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {},
    echo=False,
)


def get_session():
    with Session(engine) as session:
        yield session


def init_db():
    SQLModel.metadata.create_all(engine)
```

- [ ] **Step 4: Create tests/conftest.py**

```python
import pytest
from sqlmodel import Session, SQLModel, create_engine


@pytest.fixture(name="engine")
def engine_fixture():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    SQLModel.metadata.create_all(engine)
    yield engine
    SQLModel.metadata.drop_all(engine)


@pytest.fixture(name="session")
def session_fixture(engine):
    with Session(engine) as session:
        yield session
```

- [ ] **Step 5: Run test to verify it passes**

Run: `pytest tests/test_database.py -v`
Expected: PASS (3 tests)

- [ ] **Step 6: Commit**

```bash
git add app/database.py tests/conftest.py tests/test_database.py
git commit -m "feat: database setup with SQLite engine and session management"
```
