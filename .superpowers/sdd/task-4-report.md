# Task 4 Report: Seed Data Migration

## Status: DONE

## What I Did

### Step 1: Created `tests/test_seed.py`
Created the test file with 4 test functions as specified in the brief:
- `test_seed_teams` — verifies 48 teams across groups A-L
- `test_seed_stadiums` — verifies 16 stadiums
- `test_seed_matches` — verifies 72 group-stage matches (requires teams + stadiums first)
- `test_seed_all` — verifies the combined `seed_all()` function

### Step 2: Verified tests fail
Ran `pytest tests/test_seed.py -v` — got `ModuleNotFoundError: No module named 'app.services.seed'` as expected.

### Step 3: Created `app/services/seed.py`
Read the plan file at `docs/superpowers/plans/2026-06-26-mondiale-2026-v2-plan.md` lines 644-908 and used the exact code from there:
- `TEAMS_DATA` — 48 teams (4 per group, groups A-L)
- `STADIUMS_DATA` — 16 World Cup 2026 stadiums
- `MATCHES_DATA` — 72 group stage matches + knockout bracket placeholders
- `seed_teams()`, `seed_stadiums()`, `seed_matches()`, `seed_all()` functions

### Step 4: Verified tests pass
Ran `pytest tests/test_seed.py -v` — all 4 tests PASSED.

### Step 5: Committed
```
git add app/services/seed.py tests/test_seed.py
git commit -m "feat: add seed data for 48 teams, 16 stadiums, 72 matches"
```

## Test Results

```
tests/test_seed.py::test_seed_teams PASSED
tests/test_seed.py::test_seed_stadiums PASSED
tests/test_seed.py::test_seed_matches PASSED
tests/test_seed.py::test_seed_all PASSED

4 passed, 10 warnings in 0.24s
```

Warnings are SQLModel deprecation notices about `session.query()` vs `session.exec()` — these are from the plan's exact code and are non-blocking.

## Commits

| Hash | Message |
|------|---------|
| `4905032` | feat: add seed data for 48 teams, 16 stadiums, 72 matches |

## Concerns

- The `MATCHES_DATA` includes knockout-stage placeholder matches (round32, round16, quarter, semi, third_place, final) with placeholder team names like "1A", "W49", etc. These are skipped by `seed_matches()` because the team lookup fails (no team named "1A" exists). The test only asserts 72 group-stage matches, so this is by design — the knockout matches are placeholders for future use.
- SQLModel deprecation warnings about `session.query()` — the plan code uses this pattern. Could be updated to `session.exec()` in a future task.
