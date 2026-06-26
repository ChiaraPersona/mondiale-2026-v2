# Task 5 Report: Predictor Service

## 1. What I Did

### Step 1: Created failing test file
Created `tests/test_predictor.py` with 4 tests:
- `test_compute_team_strength_returns_float` — verifies strength is a float in [0,1]
- `test_simulate_match_returns_probabilities` — verifies match simulation returns all required probability keys and they sum to ~1.0
- `test_simulate_tournament_returns_bracket` — verifies tournament simulation returns winner and final keys
- `test_save_prediction` — verifies prediction is persisted with correct match_id and values

### Step 2: Verified tests fail
Ran `pytest tests/test_predictor.py -v` — got `ModuleNotFoundError: No module named 'app.services.predictor'` as expected.

### Step 3: Created implementation
Created `app/services/predictor.py` using the exact code from the plan file (lines 1004-1252). The module includes:
- `compute_team_strength()` — composite 0-1 score from ranking (30%), form (30%), player quality (20%), psychology (10%), home advantage (10%)
- `simulate_match()` — Monte Carlo match simulation with Poisson-distributed goals
- `simulate_tournament()` — full tournament simulation with group stage + knockout
- `save_prediction()` — persists prediction to database
- Helper functions: `_compute_ranking_score`, `_compute_form_score`, `_compute_player_quality_score`, `_compute_psychology_score`, `_compute_home_advantage`, `_poisson_goals`, `_simulate_group_stage`, `_get_knockout_teams`, `_simulate_knockout_stage`

### Step 4: Verified tests pass
Ran `pytest tests/test_predictor.py -v` — all 4 tests passed.

### Step 5: Committed
Committed both files with message: `feat: add Monte Carlo prediction engine with team strength computation`

## 2. Test Results

**Command:** `pytest tests/test_predictor.py -v`

**Output:**
```
tests/test_predictor.py::test_compute_team_strength_returns_float PASSED
tests/test_predictor.py::test_simulate_match_returns_probabilities PASSED
tests/test_predictor.py::test_simulate_tournament_returns_bracket PASSED
tests/test_predictor.py::test_save_prediction PASSED

4 passed in 2.28s
```

## 3. Commits Made

| Hash | Message |
|------|---------|
| `ed3179c` | feat: add Monte Carlo prediction engine with team strength computation |

## 4. Concerns

- Deprecation warnings from `session.query()` usage in both `seed.py` and `test_predictor.py` — these use the older SQLAlchemy API instead of SQLModel's `session.exec()`. Not blocking, but should be addressed in a future cleanup task.
- The `simulate_tournament` function's knockout stage simulation uses placeholder team names (e.g., "1A", "W49") from the match data rather than actual qualified teams, since the knockout matches reference bracket positions. This is expected behavior given the data model — the simulation correctly resolves group winners/runner-ups and feeds them through the bracket.
