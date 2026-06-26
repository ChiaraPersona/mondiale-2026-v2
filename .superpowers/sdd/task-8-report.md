# Task 8 Report: Router - Pages

## 1. What I Did

### Step 1: Created `tests/test_pages.py`
Created the test file with 9 tests covering all page routes: home, teams, team detail (404), players, player detail (404), matches, match detail (404), prediction, and admin.

### Step 2: Verified tests fail
Ran `pytest tests/test_pages.py -v` — failed with `ModuleNotFoundError: No module named 'app.main'` as expected.

### Step 3: Created `app/main.py`
Minimal FastAPI app with `init_db()` on startup, including both `pages` and `api` routers.

### Step 4: Created `app/router/pages.py`
Full pages router with 9 routes:
- `GET /` — home page with latest 10 matches
- `GET /teams` — teams grouped by group
- `GET /teams/{team_id}` — team detail with players (404 if not found)
- `GET /players` — all players
- `GET /players/{player_id}` — player detail with team (404 if not found)
- `GET /matches` — all matches ordered by date
- `GET /matches/{match_id}` — match detail with teams, stadium, prediction (404 if not found)
- `GET /prediction` — prediction page with match calendar
- `GET /admin` — admin page with scrape logs

### Step 5: Created `app/router/api.py`
Minimal placeholder with `APIRouter(prefix="/api")`.

### Step 6: Created all 10 template files
Created `app/templates/` with: `base.html`, `index.html`, `teams.html`, `team_detail.html`, `players.html`, `player_detail.html`, `matches.html`, `match_detail.html`, `prediction.html`, `admin.html`. All use Jinja2 with Tailwind CSS, HTMX, and Alpine.js. All UI text in Italian.

### Step 7: Verified tests pass
Added `init_db()` call before `TestClient` creation to ensure tables exist. All 9 tests pass.

### Step 8: Committed
Committed all 14 files.

## 2. Test Results

**Command:** `pytest tests/test_pages.py -v`

**Output:**
```
tests/test_pages.py::test_home_page PASSED
tests/test_pages.py::test_teams_page PASSED
tests/test_pages.py::test_team_detail_not_found PASSED
tests/test_pages.py::test_players_page PASSED
tests/test_pages.py::test_player_detail_not_found PASSED
tests/test_pages.py::test_matches_page PASSED
tests/test_pages.py::test_match_detail_not_found PASSED
tests/test_pages.py::test_prediction_page PASSED
tests/test_pages.py::test_admin_page PASSED

9 passed in 0.50s
```

## 3. Commits

| Hash | Message |
|------|---------|
| `09430ed` | feat: add page routes and all Jinja2 templates |

## 4. Concerns

- The `on_event("startup")` pattern is deprecated in newer FastAPI versions — should migrate to lifespan handlers in a future task.
- The `TemplateResponse` parameter order warning (request should be first arg) — minor, can be fixed later.
- Tests use the real `mondiale.db` file (not an in-memory DB) — this is consistent with the plan's test code but could cause test isolation issues if other tests run concurrently.
