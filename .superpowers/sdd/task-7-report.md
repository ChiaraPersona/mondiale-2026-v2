### Task 7 Report

**Status:** DONE

**What I did:**
Created `app/services/scheduler.py` with the exact code from the task brief. The module provides:
- A `BackgroundScheduler` instance and a `Scraper` instance at module level
- `_scrape_rankings_job()` and `_scrape_weather_job()` — internal job functions that create a session and call the respective scraper methods
- `start_scheduler()` — registers two interval jobs (rankings every 24h, weather every 6h) and starts the scheduler
- `stop_scheduler()` — shuts down the scheduler if running

**Commits:**
- `ecff052` — feat: add APScheduler with ranking and weather jobs

**Concerns:** None.
