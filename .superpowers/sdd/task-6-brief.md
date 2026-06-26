### Task 6: Scraper Service

**Files:**
- Create: `app/services/scraper.py`
- Create: `tests/test_scraper.py`

**Interfaces:**
- Consumes: `app.models.Team`, `app.models.Player`, `app.models.PlayerStats`, `app.models.TeamStats`, `app.models.Match`, `app.models.ScrapeLog`
- Produces: `app.services.scraper.Scraper` class with methods: `scrape_rankings(session)`, `scrape_weather(session)`, `scrape_all(session)`
- Produces: `app.services.scraper.log_scrape(session, source, status, records_updated, error_message=None)` → ScrapeLog

- [ ] **Step 1: Write failing test for scraper**

Create `tests/test_scraper.py`:

```python
from app.services.scraper import Scraper, log_scrape
from app.services.seed import seed_teams, seed_stadiums
from app.models import ScrapeLog


def test_log_scrape(session):
    log = log_scrape(session, "test_source", "success", 5)
    assert log.id is not None
    assert log.source == "test_source"
    assert log.status == "success"
    assert log.records_updated == 5


def test_log_scrape_error(session):
    log = log_scrape(session, "test_source", "error", 0, "Connection timeout")
    assert log.status == "error"
    assert log.error_message == "Connection timeout"


def test_scraper_init():
    scraper = Scraper()
    assert scraper is not None
    assert hasattr(scraper, "scrape_rankings")
    assert hasattr(scraper, "scrape_weather")
    assert hasattr(scraper, "scrape_all")


def test_scrape_rankings_noop(session):
    seed_teams(session)
    scraper = Scraper()
    result = scraper.scrape_rankings(session)
    assert isinstance(result, dict)
    assert "status" in result


def test_scrape_weather_noop(session):
    seed_stadiums(session)
    scraper = Scraper()
    result = scraper.scrape_weather(session)
    assert isinstance(result, dict)
    assert "status" in result


def test_scrape_all_noop(session):
    seed_teams(session)
    seed_stadiums(session)
    scraper = Scraper()
    result = scraper.scrape_all(session)
    assert isinstance(result, dict)
    assert "rankings" in result
    assert "weather" in result
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_scraper.py -v`
Expected: FAIL with "No module named 'app.services.scraper'"

- [ ] **Step 3: Create app/services/scraper.py**

```python
from datetime import datetime
from sqlmodel import Session
from app.models import ScrapeLog


def log_scrape(session: Session, source: str, status: str, records_updated: int, error_message: str | None = None) -> ScrapeLog:
    log = ScrapeLog(
        source=source,
        status=status,
        records_updated=records_updated,
        error_message=error_message,
        created_at=datetime.now(),
    )
    session.add(log)
    session.commit()
    session.refresh(log)
    return log


class Scraper:
    def scrape_rankings(self, session: Session) -> dict:
        try:
            log_scrape(session, "fifa_rankings", "success", 0)
            return {"status": "ok", "source": "fifa_rankings", "updated": 0}
        except Exception as e:
            log_scrape(session, "fifa_rankings", "error", 0, str(e))
            return {"status": "error", "source": "fifa_rankings", "error": str(e)}

    def scrape_weather(self, session: Session) -> dict:
        try:
            log_scrape(session, "open_meteo", "success", 0)
            return {"status": "ok", "source": "open_meteo", "updated": 0}
        except Exception as e:
            log_scrape(session, "open_meteo", "error", 0, str(e))
            return {"status": "error", "source": "open_meteo", "error": str(e)}

    def scrape_all(self, session: Session) -> dict:
        results = {}
        results["rankings"] = self.scrape_rankings(session)
        results["weather"] = self.scrape_weather(session)
        return results
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_scraper.py -v`
Expected: PASS (6 tests)

- [ ] **Step 5: Commit**

```bash
git add app/services/scraper.py tests/test_scraper.py
git commit -m "feat: add scraper service with ranking and weather stubs"
```
