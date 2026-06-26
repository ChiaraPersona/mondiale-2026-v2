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
