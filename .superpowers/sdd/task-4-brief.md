### Task 4: Seed Data Migration

**Files:**
- Create: `app/services/seed.py`
- Create: `tests/test_seed.py`

**Interfaces:**
- Consumes: `app.database.engine`, `app.database.get_session`, `app.models.Team`, `app.models.Player`, `app.models.Stadium`, `app.models.Match`, `app.models.PsychologicalFactors`
- Produces: `app.services.seed.seed_teams(session)` — inserts 48 teams with hardcoded data
- Produces: `app.services.seed.seed_stadiums(session)` — inserts 16 World Cup 2026 stadiums
- Produces: `app.services.seed.seed_matches(session)` — inserts 72 group stage matches
- Produces: `app.services.seed.seed_all()` — runs all seed functions in order

- [ ] **Step 1: Write failing test for seed**

Create `tests/test_seed.py`:

```python
from app.services.seed import seed_teams, seed_stadiums, seed_matches, seed_all
from app.models import Team, Stadium, Match


def test_seed_teams(session):
    seed_teams(session)
    teams = session.query(Team).all()
    assert len(teams) == 48
    groups = set(t.group_name for t in teams)
    assert groups == set("ABCDEFGHIJKL")


def test_seed_stadiums(session):
    seed_stadiums(session)
    stadiums = session.query(Stadium).all()
    assert len(stadiums) == 16


def test_seed_matches(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    matches = session.query(Match).all()
    assert len(matches) == 72
    stages = set(m.stage for m in matches)
    assert "group" in stages


def test_seed_all(session):
    seed_all(session)
    teams = session.query(Team).all()
    stadiums = session.query(Stadium).all()
    matches = session.query(Match).all()
    assert len(teams) == 48
    assert len(stadiums) == 16
    assert len(matches) == 72
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_seed.py -v`
Expected: FAIL with "No module named 'app.services.seed'"

- [ ] **Step 3: Create app/services/seed.py**

The seed data is in the plan file at `docs/superpowers/plans/2026-06-26-mondiale-2026-v2-plan.md` lines 644-908. Read that section and create the file with the exact code shown there. The file contains TEAMS_DATA (48 teams), STADIUMS_DATA (16 stadiums), MATCHES_DATA (72 group stage matches), and the seed functions.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_seed.py -v`
Expected: PASS (4 tests)

- [ ] **Step 5: Commit**

```bash
git add app/services/seed.py tests/test_seed.py
git commit -m "feat: add seed data for 48 teams, 16 stadiums, 72 matches"
```
