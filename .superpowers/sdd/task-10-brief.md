### Task 10: Main App Integration

**Files:**
- Modify: `app/main.py` (add seed on startup, scheduler)
- Modify: `tests/conftest.py` (add seed to test DB)

- [ ] **Step 1: Update app/main.py with seed and scheduler**

```python
from fastapi import FastAPI
from sqlmodel import Session
from app.database import init_db, engine
from app.services.seed import seed_all
from app.services.scheduler import start_scheduler, stop_scheduler
from app.router import pages, api

app = FastAPI(title="Mondiale 2026 v2")

app.include_router(pages.router)
app.include_router(api.router)


@app.on_event("startup")
def on_startup():
    init_db()
    with Session(engine) as session:
        from app.models import Team
        from sqlmodel import select
        existing = session.exec(select(Team)).first()
        if not existing:
            seed_all(session)
    start_scheduler()


@app.on_event("shutdown")
def on_shutdown():
    stop_scheduler()
```

- [ ] **Step 2: Update tests/conftest.py to seed test data**

```python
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
```

- [ ] **Step 3: Run all tests**

Run: `pytest tests/ -v`
Expected: ALL PASS

- [ ] **Step 4: Commit**

```bash
git add app/main.py tests/conftest.py
git commit -m "feat: integrate seed data on startup and scheduler"
```
