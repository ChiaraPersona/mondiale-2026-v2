### Task 11: Final Verification

- [ ] **Step 1: Run full test suite**

Run: `pytest tests/ -v --tb=short`
Expected: All tests pass

- [ ] **Step 2: Start the app and verify it works**

Run: `python run.py`
Expected: App starts on http://127.0.0.1:8000

- [ ] **Step 3: Verify key pages load**

Open browser and check:
- http://127.0.0.1:8000/ — home page with matches
- http://127.0.0.1:8000/teams — 48 teams in 12 groups
- http://127.0.0.1:8000/teams/1 — team detail
- http://127.0.0.1:8000/matches — 72 matches
- http://127.0.0.1:8000/prediction — prediction page
- http://127.0.0.1:8000/admin — admin page

- [ ] **Step 4: Commit any final fixes**

```bash
git add -A
git commit -m "chore: final integration and verification"
```
