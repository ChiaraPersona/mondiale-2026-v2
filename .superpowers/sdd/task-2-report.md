# Task 2 Report: Database Setup

## 1. What I Did

### Step 1: Created `tests/test_database.py`
Wrote three failing tests as specified in the brief:
- `test_engine_is_sqlite` — verifies the engine URL contains "sqlite"
- `test_get_session_yields_session` — verifies `get_session()` yields a valid session
- `test_init_db_creates_tables` — verifies `init_db()` creates tables (at least 0)

### Step 2: Verified tests fail
Ran `python -m pytest tests/test_database.py -v`. Result: **1 error** — `ModuleNotFoundError: No module named 'app.database'`. Confirmed TDD red phase.

### Step 3: Created `app/database.py`
Implemented the database module with:
- `engine` — SQLAlchemy engine using `settings.database_url` from `app.config`
- `get_session()` — generator yielding a SQLModel Session
- `init_db()` — creates all tables from `SQLModel.metadata`

### Step 4: Created `tests/conftest.py`
Added two fixtures:
- `engine` — in-memory SQLite engine with tables created/dropped per test
- `session` — yields a test session using the engine fixture

### Step 5: Verified tests pass
Ran `python -m pytest tests/test_database.py -v`. Result: **3 passed in 0.15s**. Confirmed TDD green phase.

### Step 6: Committed
Committed all three files with message: `feat: database setup with SQLite engine and session management`

## 2. Test Results

**Command:** `python -m pytest tests/test_database.py -v`

**Output:**
```
tests/test_database.py::test_engine_is_sqlite PASSED
tests/test_database.py::test_get_session_yields_session PASSED
tests/test_database.py::test_init_db_creates_tables PASSED

3 passed in 0.15s
```

## 3. Commits Made

| Hash | Message |
|------|---------|
| `841fec1` | feat: database setup with SQLite engine and session management |

## 4. Concerns

None.
