### Task 8: Router - Pages

**Files:**
- Create: `app/router/pages.py`
- Create: `app/router/api.py` (minimal placeholder)
- Create: `app/main.py` (minimal)
- Create: `tests/test_pages.py`
- Create: `app/templates/base.html`
- Create: `app/templates/index.html`
- Create: `app/templates/teams.html`
- Create: `app/templates/team_detail.html`
- Create: `app/templates/players.html`
- Create: `app/templates/player_detail.html`
- Create: `app/templates/matches.html`
- Create: `app/templates/match_detail.html`
- Create: `app/templates/prediction.html`
- Create: `app/templates/admin.html`

**Interfaces:**
- Consumes: `app.database.get_session`, `app.models.*`
- Produces: FastAPI APIRouter with routes: `GET /`, `GET /teams`, `GET /teams/{id}`, `GET /players`, `GET /players/{id}`, `GET /matches`, `GET /matches/{id}`, `GET /prediction`, `GET /admin`

**IMPORTANT:** The full code for all files is in the plan file at `docs/superpowers/plans/2026-06-26-mondiale-2026-v2-plan.md` lines 1453-1870. Read that section and create all files with the exact code shown there.

- [ ] **Step 1: Write failing test for pages** — create `tests/test_pages.py` (code in plan lines 1467-1519)
- [ ] **Step 2: Run test to verify it fails** — `pytest tests/test_pages.py -v`
- [ ] **Step 3: Create app/main.py** (code in plan lines 1528-1542)
- [ ] **Step 4: Create app/router/pages.py** (code in plan lines 1546-1632)
- [ ] **Step 5: Create app/router/api.py** (code in plan lines 1636-1640)
- [ ] **Step 6: Create all 10 template files** (code in plan lines 1644-1870)
- [ ] **Step 7: Run test to verify it passes** — `pytest tests/test_pages.py -v`
- [ ] **Step 8: Commit** — `git add app/main.py app/router/pages.py app/router/api.py app/templates/ tests/test_pages.py; git commit -m "feat: add page routes and all Jinja2 templates"`
