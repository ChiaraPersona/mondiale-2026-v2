import math
from app.services.predictor import compute_team_strength, simulate_match, simulate_tournament, save_prediction
from app.services.seed import seed_teams, seed_stadiums, seed_matches
from app.models import Match, Team, Prediction


def test_compute_team_strength_returns_float(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    team = session.query(Team).filter(Team.name == "Francia").first()
    match = session.query(Match).first()
    strength = compute_team_strength(session, team.id, match)
    assert isinstance(strength, float)
    assert 0.0 <= strength <= 1.0


def test_simulate_match_returns_probabilities(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    match = session.query(Match).first()
    result = simulate_match(session, match, iterations=100)
    assert "home_win_prob" in result
    assert "draw_prob" in result
    assert "away_win_prob" in result
    assert "predicted_home_score" in result
    assert "predicted_away_score" in result
    assert "over_2_5_prob" in result
    total = result["home_win_prob"] + result["draw_prob"] + result["away_win_prob"]
    assert math.isclose(total, 1.0, rel_tol=0.01)


def test_simulate_tournament_returns_bracket(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    result = simulate_tournament(session, iterations=10)
    assert "winner" in result
    assert "final" in result
    assert isinstance(result["winner"], str)


def test_save_prediction(session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
    match = session.query(Match).first()
    result = {"home_win_prob": 0.4, "draw_prob": 0.3, "away_win_prob": 0.3, "predicted_home_score": 1.5, "predicted_away_score": 1.2, "over_2_5_prob": 0.55}
    pred = save_prediction(session, match.id, result)
    assert pred.id is not None
    assert pred.match_id == match.id
    assert pred.home_win_prob == 0.4
