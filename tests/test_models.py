from datetime import date, datetime
from app.models import Team, Player, PlayerStats, TeamStats, Match, MatchScorer, Stadium, PsychologicalFactors, Prediction, ScrapeLog


def test_create_team(session):
    team = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    session.add(team)
    session.commit()
    assert team.id is not None
    assert team.name == "Italia"


def test_create_player(session):
    team = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    session.add(team)
    session.commit()
    player = Player(team_id=team.id, name="Barella", role="Centrocampista", club="Inter", is_starter=True, status="Convocato", flag_url="/static/flags/ita.svg")
    session.add(player)
    session.commit()
    assert player.id is not None
    assert player.team_id == team.id


def test_create_player_stats(session):
    team = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    session.add(team)
    session.commit()
    player = Player(team_id=team.id, name="Barella", role="Centrocampista", club="Inter", is_starter=True, status="Convocato", flag_url="/static/flags/ita.svg")
    session.add(player)
    session.commit()
    stats = PlayerStats(player_id=player.id, season="2025-26", appearances=30, starts=28, goals=5, assists=8, avg_rating=7.2, minutes=2500, yellow_cards=3, red_cards=0, sample_size=15, source_url="https://example.com")
    session.add(stats)
    session.commit()
    assert stats.id is not None
    assert stats.player_id == player.id


def test_create_team_stats(session):
    team = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    session.add(team)
    session.commit()
    ts = TeamStats(team_id=team.id, match_date=date(2026, 6, 1), opponent="Francia", score_home=2, score_away=1, is_home=True, xg_for=1.8, xg_against=0.9, possession=52.0, shots_for=14, shots_against=10, shots_on_target_for=5, shots_on_target_against=3, corners_for=6, corners_against=4, yellow_cards=2, red_cards=0, fouls=12, offsides=3, source_url="https://example.com")
    session.add(ts)
    session.commit()
    assert ts.id is not None


def test_create_match(session):
    team_a = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    team_b = Team(name="Francia", fifa_code="FRA", group_name="A", confed="UEFA", fifa_rank=2, tier="favorite", wc_index=92, coach="Deschamps", formation="4-2-3-1", flag_url="/static/flags/fra.svg")
    session.add_all([team_a, team_b])
    session.commit()
    match = Match(home_team_id=team_a.id, away_team_id=team_b.id, match_date=datetime(2026, 6, 15, 21, 0), stage="group", group_name="A", status="scheduled", source_url="https://example.com")
    session.add(match)
    session.commit()
    assert match.id is not None
    assert match.home_team_id == team_a.id


def test_create_match_scorer(session):
    team_a = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    team_b = Team(name="Francia", fifa_code="FRA", group_name="A", confed="UEFA", fifa_rank=2, tier="favorite", wc_index=92, coach="Deschamps", formation="4-2-3-1", flag_url="/static/flags/fra.svg")
    session.add_all([team_a, team_b])
    session.commit()
    player = Player(team_id=team_a.id, name="Barella", role="Centrocampista", club="Inter", is_starter=True, status="Convocato", flag_url="/static/flags/ita.svg")
    session.add(player)
    session.commit()
    match = Match(home_team_id=team_a.id, away_team_id=team_b.id, match_date=datetime(2026, 6, 15, 21, 0), stage="group", group_name="A", status="finished", home_score=2, away_score=1, source_url="https://example.com")
    session.add(match)
    session.commit()
    scorer = MatchScorer(match_id=match.id, player_id=player.id, goals=1, is_penalty=False)
    session.add(scorer)
    session.commit()
    assert scorer.id is not None


def test_create_stadium(session):
    stadium = Stadium(name="MetLife Stadium", city="East Rutherford", country="USA", capacity=82500, altitude=3, avg_temp_june=24.5, avg_humidity=65.0)
    session.add(stadium)
    session.commit()
    assert stadium.id is not None


def test_create_psychological_factors(session):
    team = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    session.add(team)
    session.commit()
    pf = PsychologicalFactors(team_id=team.id, motivation=85, pressure=70, emotional_moment=5, note="Campioni in carica")
    session.add(pf)
    session.commit()
    assert pf.id is not None


def test_create_prediction(session):
    team_a = Team(name="Italia", fifa_code="ITA", group_name="A", confed="UEFA", fifa_rank=10, tier="contender", wc_index=85, coach="Spalletti", formation="4-3-3", flag_url="/static/flags/ita.svg")
    team_b = Team(name="Francia", fifa_code="FRA", group_name="A", confed="UEFA", fifa_rank=2, tier="favorite", wc_index=92, coach="Deschamps", formation="4-2-3-1", flag_url="/static/flags/fra.svg")
    session.add_all([team_a, team_b])
    session.commit()
    match = Match(home_team_id=team_a.id, away_team_id=team_b.id, match_date=datetime(2026, 6, 15, 21, 0), stage="group", group_name="A", status="scheduled", source_url="https://example.com")
    session.add(match)
    session.commit()
    pred = Prediction(match_id=match.id, home_win_prob=0.35, draw_prob=0.30, away_win_prob=0.35, predicted_home_score=1.2, predicted_away_score=1.3, over_2_5_prob=0.55, model_version="1.0.0", simulation_count=10000, created_at=datetime.now())
    session.add(pred)
    session.commit()
    assert pred.id is not None


def test_create_scrape_log(session):
    log = ScrapeLog(source="diretta", status="success", records_updated=48, created_at=datetime.now())
    session.add(log)
    session.commit()
    assert log.id is not None
