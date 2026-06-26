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
