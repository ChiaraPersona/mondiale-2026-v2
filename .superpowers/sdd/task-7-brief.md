### Task 7: Scheduler Service

**Files:**
- Create: `app/services/scheduler.py`

**Interfaces:**
- Consumes: `app.services.scraper.Scraper`, `app.database.Session`, `app.database.engine`
- Produces: `app.services.scheduler.start_scheduler()` — initializes and starts APScheduler with all jobs
- Produces: `app.services.scheduler.stop_scheduler()` — shuts down the scheduler

- [ ] **Step 1: Create app/services/scheduler.py**

```python
from apscheduler.schedulers.background import BackgroundScheduler
from app.services.scraper import Scraper
from app.database import Session, engine

scheduler = BackgroundScheduler()
scraper = Scraper()


def _scrape_rankings_job():
    with Session(engine) as session:
        scraper.scrape_rankings(session)


def _scrape_weather_job():
    with Session(engine) as session:
        scraper.scrape_weather(session)


def start_scheduler():
    scheduler.add_job(_scrape_rankings_job, "interval", hours=24, id="rankings")
    scheduler.add_job(_scrape_weather_job, "interval", hours=6, id="weather")
    scheduler.start()


def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown(wait=False)
```

- [ ] **Step 2: Commit**

```bash
git add app/services/scheduler.py
git commit -m "feat: add APScheduler with ranking and weather jobs"
```
