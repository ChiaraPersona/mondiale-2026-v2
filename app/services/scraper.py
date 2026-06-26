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
