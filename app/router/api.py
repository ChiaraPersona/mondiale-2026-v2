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
