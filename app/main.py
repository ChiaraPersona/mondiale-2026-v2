from fastapi import FastAPI
from sqlmodel import Session
from app.database import init_db, engine
from app.services.seed import seed_all
from app.services.scheduler import start_scheduler, stop_scheduler
from app.router import pages, api

app = FastAPI(title="Mondiale 2026 v2")

app.include_router(pages.router)
app.include_router(api.router)


@app.on_event("startup")
def on_startup():
    init_db()
    with Session(engine) as session:
        from app.models import Team
        from sqlmodel import select
        existing = session.exec(select(Team)).first()
        if not existing:
            seed_all(session)
    start_scheduler()


@app.on_event("shutdown")
def on_shutdown():
    stop_scheduler()
