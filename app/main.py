from fastapi import FastAPI
from app.database import init_db
from app.router import pages, api

app = FastAPI(title="Mondiale 2026 v2")

app.include_router(pages.router)
app.include_router(api.router)


@app.on_event("startup")
def on_startup():
    init_db()
