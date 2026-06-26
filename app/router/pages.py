from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select
from app.database import get_session
from app.models import Team, Player, Match, Stadium, Prediction, ScrapeLog

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def home(request: Request, session: Session = Depends(get_session)):
    matches = session.exec(
        select(Match).order_by(Match.match_date).limit(10)
    ).all()
    return templates.TemplateResponse("index.html", {"request": request, "matches": matches})


@router.get("/teams", response_class=HTMLResponse)
def teams_list(request: Request, session: Session = Depends(get_session)):
    teams = session.exec(select(Team).order_by(Team.group_name, Team.name)).all()
    groups = {}
    for t in teams:
        groups.setdefault(t.group_name, []).append(t)
    return templates.TemplateResponse("teams.html", {"request": request, "groups": groups})


@router.get("/teams/{team_id}", response_class=HTMLResponse)
def team_detail(request: Request, team_id: int, session: Session = Depends(get_session)):
    team = session.get(Team, team_id)
    if not team:
        return HTMLResponse("Squadra non trovata", status_code=404)
    players = session.exec(select(Player).where(Player.team_id == team_id)).all()
    return templates.TemplateResponse("team_detail.html", {"request": request, "team": team, "players": players})


@router.get("/players", response_class=HTMLResponse)
def players_list(request: Request, session: Session = Depends(get_session)):
    players = session.exec(select(Player).order_by(Player.name)).all()
    return templates.TemplateResponse("players.html", {"request": request, "players": players})


@router.get("/players/{player_id}", response_class=HTMLResponse)
def player_detail(request: Request, player_id: int, session: Session = Depends(get_session)):
    player = session.get(Player, player_id)
    if not player:
        return HTMLResponse("Giocatore non trovato", status_code=404)
    team = session.get(Team, player.team_id)
    return templates.TemplateResponse("player_detail.html", {"request": request, "player": player, "team": team})


@router.get("/matches", response_class=HTMLResponse)
def matches_list(request: Request, session: Session = Depends(get_session)):
    matches = session.exec(select(Match).order_by(Match.match_date)).all()
    return templates.TemplateResponse("matches.html", {"request": request, "matches": matches})


@router.get("/matches/{match_id}", response_class=HTMLResponse)
def match_detail(request: Request, match_id: int, session: Session = Depends(get_session)):
    match = session.get(Match, match_id)
    if not match:
        return HTMLResponse("Partita non trovata", status_code=404)
    home_team = session.get(Team, match.home_team_id)
    away_team = session.get(Team, match.away_team_id)
    stadium = session.get(Stadium, match.stadium_id) if match.stadium_id else None
    prediction = session.exec(
        select(Prediction).where(Prediction.match_id == match_id).order_by(Prediction.created_at.desc())
    ).first()
    return templates.TemplateResponse("match_detail.html", {
        "request": request, "match": match, "home_team": home_team,
        "away_team": away_team, "stadium": stadium, "prediction": prediction,
    })


@router.get("/prediction", response_class=HTMLResponse)
def prediction_page(request: Request, session: Session = Depends(get_session)):
    matches = session.exec(select(Match).order_by(Match.match_date)).all()
    return templates.TemplateResponse("prediction.html", {"request": request, "matches": matches})


@router.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, session: Session = Depends(get_session)):
    logs = session.exec(select(ScrapeLog).order_by(ScrapeLog.created_at.desc()).limit(20)).all()
    return templates.TemplateResponse("admin.html", {"request": request, "logs": logs})
