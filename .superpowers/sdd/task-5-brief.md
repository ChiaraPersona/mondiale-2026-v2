### Task 5: Predictor Service

**Files:**
- Create: `app/services/predictor.py`
- Create: `tests/test_predictor.py`

**Interfaces:**
- Consumes: `app.models.Team`, `app.models.Player`, `app.models.PlayerStats`, `app.models.TeamStats`, `app.models.Match`, `app.models.Stadium`, `app.models.PsychologicalFactors`, `app.models.Prediction`
- Produces: `app.services.predictor.compute_team_strength(session, team_id, match)` → float — composite strength score 0-1
- Produces: `app.services.predictor.simulate_match(session, match, iterations=10000)` → dict with home_win_prob, draw_prob, away_win_prob, predicted_home_score, predicted_away_score, over_2_5_prob
- Produces: `app.services.predictor.simulate_tournament(session, iterations=1000)` → dict with bracket results, team probabilities
- Produces: `app.services.predictor.save_prediction(session, match_id, result)` → Prediction instance

- [ ] **Step 1: Write failing test for predictor**

Create `tests/test_predictor.py`:

```python
import math
from app.services.predictor import compute_team_strength, simulate_match, simulate_tournament, save_prediction
from app.services.seed import seed_teams, seed_stadiums, seed_matches
from app.models import Match, Team, Prediction


def test_compute_team_strength_returns_float(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    team = session.query(Team).filter(Team.name == "Francia").first()
    match = session.query(Match).first()
    strength = compute_team_strength(session, team.id, match)
    assert isinstance(strength, float)
    assert 0.0 <= strength <= 1.0


def test_simulate_match_returns_probabilities(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    match = session.query(Match).first()
    result = simulate_match(session, match, iterations=100)
    assert "home_win_prob" in result
    assert "draw_prob" in result
    assert "away_win_prob" in result
    assert "predicted_home_score" in result
    assert "predicted_away_score" in result
    assert "over_2_5_prob" in result
    total = result["home_win_prob"] + result["draw_prob"] + result["away_win_prob"]
    assert math.isclose(total, 1.0, rel_tol=0.01)


def test_simulate_tournament_returns_bracket(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    result = simulate_tournament(session, iterations=10)
    assert "winner" in result
    assert "final" in result
    assert isinstance(result["winner"], str)


def test_save_prediction(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    match = session.query(Match).first()
    result = {"home_win_prob": 0.4, "draw_prob": 0.3, "away_win_prob": 0.3, "predicted_home_score": 1.5, "predicted_away_score": 1.2, "over_2_5_prob": 0.55}
    pred = save_prediction(session, match.id, result)
    assert pred.id is not None
    assert pred.match_id == match.id
    assert pred.home_win_prob == 0.4
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_predictor.py -v`
Expected: FAIL with "No module named 'app.services.predictor'"

- [ ] **Step 3: Create app/services/predictor.py**

The full predictor code is in the plan file at `docs/superpowers/plans/2026-06-26-mondiale-2026-v2-plan.md` lines 1004-1252. Read that section and create the file with the exact code shown there.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_predictor.py -v`
Expected: PASS (4 tests)

- [ ] **Step 5: Commit**

```bash
git add app/services/predictor.py tests/test_predictor.py
git commit -m "feat: add Monte Carlo prediction engine with team strength computation"
```
