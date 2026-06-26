from app.services.seed import seed_teams, seed_stadiums, seed_matches, seed_all
from app.models import Team, Stadium, Match


def test_seed_teams(session):
    seed_teams(session)
    teams = session.query(Team).all()
    assert len(teams) == 48
    groups = set(t.group_name for t in teams)
    assert groups == set("ABCDEFGHIJKL")


def test_seed_stadiums(session):
    seed_stadiums(session)
    stadiums = session.query(Stadium).all()
    assert len(stadiums) == 16


def test_seed_matches(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    matches = session.query(Match).all()
    assert len(matches) == 72
    stages = set(m.stage for m in matches)
    assert "group" in stages


def test_seed_all(session):
    seed_all(session)
    teams = session.query(Team).all()
    stadiums = session.query(Stadium).all()
    matches = session.query(Match).all()
    assert len(teams) == 48
    assert len(stadiums) == 16
    assert len(matches) == 72
