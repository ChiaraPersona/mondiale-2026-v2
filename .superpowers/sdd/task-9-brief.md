### Task 9: Router - API

**Files:**
- Modify: `app/router/api.py`
- Create: `tests/test_api.py`

**Interfaces:**
- Consumes: `app.services.predictor.simulate_tournament`, `app.services.scraper.Scraper`, `app.database.get_session`
- Produces: `POST /api/simulate`, `POST /api/scrape/run`, `GET /api/scrape/status`, `GET /api/scrape/logs`

- [ ] **Step 1: Write failing test for API**

Create `tests/test_api.py`:

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_simulate_endpoint():
    response = client.post("/api/simulate")
    assert response.status_code == 200


def test_scrape_run_endpoint():
    response = client.post("/api/scrape/run")
    assert response.status_code == 200
    data = response.json()
    assert "rankings" in data


def test_scrape_status_endpoint():
    response = client.get("/api/scrape/status")
    assert response.status_code == 200


def test_scrape_logs_endpoint():
    response = client.get("/api/scrape/logs")
    assert response.status_code == 200
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_api.py -v`
Expected: FAIL (404 on /api/simulate)

- [ ] **Step 3: Update app/router/api.py**

```python
from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.services.predictor import simulate_tournament
from app.services.scraper import Scraper
from app.models import ScrapeLog

router = APIRouter(prefix="/api")
scraper = Scraper()


@router.post("/simulate")
def run_simulation(session: Session = Depends(get_session)):
    result = simulate_tournament(session, iterations=100)
    return {
        "winner": result["winner"],
        "iterations": result["iterations"],
        "message": f"Vincitore previsto: {result['winner']}",
    }


@router.post("/scrape/run")
def run_scrape(session: Session = Depends(get_session)):
    result = scraper.scrape_all(session)
    return result


@router.get("/scrape/status")
def scrape_status():
    return {"status": "idle"}


@router.get("/scrape/logs")
def scrape_logs(session: Session = Depends(get_session)):
    logs = session.exec(select(ScrapeLog).order_by(ScrapeLog.created_at.desc()).limit(20)).all()
    return [
        {
            "id": log.id,
            "source": log.source,
            "status": log.status,
            "records_updated": log.records_updated,
            "error_message": log.error_message,
            "created_at": log.created_at.isoformat(),
        }
        for log in logs
    ]
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_api.py -v`
Expected: PASS (4 tests)

- [ ] **Step 5: Commit**

```bash
git add app/router/api.py tests/test_api.py
git commit -m "feat: add API endpoints for simulation, scraping, and logs"
```
