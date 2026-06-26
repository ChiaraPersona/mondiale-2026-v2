import random
import math
from datetime import datetime
from sqlmodel import Session, select
from app.models import Team, Player, PlayerStats, TeamStats, Match, Stadium, PsychologicalFactors, Prediction


def compute_team_strength(session: Session, team_id: int, match: Match) -> float:
    team = session.get(Team, team_id)
    if not team:
        return 0.5

    ranking_score = _compute_ranking_score(team)
    form_score = _compute_form_score(session, team_id)
    player_score = _compute_player_quality_score(session, team_id)
    psychology_score = _compute_psychology_score(session, team_id)
    home_advantage = _compute_home_advantage(match, team_id, session)

    strength = (
        ranking_score * 0.30 +
        form_score * 0.30 +
        player_score * 0.20 +
        psychology_score * 0.10 +
        home_advantage * 0.10
    )
    return max(0.0, min(1.0, strength))


def _compute_ranking_score(team: Team) -> float:
    if team.fifa_rank and team.fifa_rank <= 50:
        return 1.0 - (team.fifa_rank - 1) / 100
    return max(0.1, 0.5 - (team.fifa_rank - 50) / 200 if team.fifa_rank else 0.3)


def _compute_form_score(session: Session, team_id: int) -> float:
    stats = session.exec(
        select(TeamStats).where(TeamStats.team_id == team_id).order_by(TeamStats.match_date.desc()).limit(15)
    ).all()
    if not stats:
        return 0.5
    total = 0.0
    for s in stats:
        if s.score_home > s.score_away:
            total += 1.0
        elif s.score_home == s.score_away:
            total += 0.5
    return total / len(stats)


def _compute_player_quality_score(session: Session, team_id: int) -> float:
    players = session.exec(
        select(Player).where(Player.team_id == team_id, Player.is_starter == True)
    ).all()
    if not players:
        return 0.5
    ratings = []
    for p in players:
        stats = session.exec(
            select(PlayerStats).where(PlayerStats.player_id == p.id).order_by(PlayerStats.season.desc()).limit(1)
        ).first()
        if stats and stats.avg_rating > 0:
            ratings.append(stats.avg_rating)
    if not ratings:
        return 0.5
    avg = sum(ratings) / len(ratings)
    return min(1.0, max(0.0, (avg - 5.0) / 5.0))


def _compute_psychology_score(session: Session, team_id: int) -> float:
    pf = session.exec(
        select(PsychologicalFactors).where(PsychologicalFactors.team_id == team_id)
    ).first()
    if not pf:
        return 0.5
    base = pf.motivation / 100.0
    pressure_penalty = (pf.pressure / 100.0) * 0.1
    emotion_bonus = pf.emotional_moment / 100.0
    return max(0.0, min(1.0, base - pressure_penalty + emotion_bonus))


def _compute_home_advantage(match: Match, team_id: int, session: Session) -> float:
    if match.home_team_id == team_id:
        advantage = 0.55
        if match.stadium_id:
            stadium = session.get(Stadium, match.stadium_id)
            if stadium:
                if stadium.altitude > 1500:
                    advantage += 0.05
                if stadium.avg_temp_june > 30:
                    advantage += 0.02
        return advantage
    return 0.45


def simulate_match(session: Session, match: Match, iterations: int = 10000) -> dict:
    home_wins = 0
    away_wins = 0
    draws = 0
    home_goals_total = 0.0
    away_goals_total = 0.0
    over_2_5_count = 0

    for _ in range(iterations):
        home_strength = compute_team_strength(session, match.home_team_id, match)
        away_strength = compute_team_strength(session, match.away_team_id, match)
        noise_home = random.gauss(0, 0.08)
        noise_away = random.gauss(0, 0.08)
        home_eff = max(0, home_strength + noise_home)
        away_eff = max(0, away_strength + noise_away)

        home_goals = _poisson_goals(home_eff * 2.5)
        away_goals = _poisson_goals(away_eff * 2.0)

        home_goals_total += home_goals
        away_goals_total += away_goals

        if home_goals > away_goals:
            home_wins += 1
        elif away_goals > home_goals:
            away_wins += 1
        else:
            draws += 1

        if home_goals + away_goals > 2.5:
            over_2_5_count += 1

    return {
        "home_win_prob": home_wins / iterations,
        "draw_prob": draws / iterations,
        "away_win_prob": away_wins / iterations,
        "predicted_home_score": home_goals_total / iterations,
        "predicted_away_score": away_goals_total / iterations,
        "over_2_5_prob": over_2_5_count / iterations,
    }


def _poisson_goals(lmbda: float) -> int:
    if lmbda <= 0:
        return 0
    l = math.exp(-lmbda)
    k = 0
    p = 1.0
    while p > l:
        k += 1
        p *= random.random()
    return k - 1


def simulate_tournament(session: Session, iterations: int = 1000) -> dict:
    matches = session.exec(
        select(Match).order_by(Match.match_date)
    ).all()

    winner_counts = {}
    final_appearances = {}

    for _ in range(iterations):
        group_standings = _simulate_group_stage(session, matches)
        knockout_teams = _get_knockout_teams(group_standings)
        winner = _simulate_knockout_stage(session, matches, knockout_teams)
        winner_counts[winner] = winner_counts.get(winner, 0) + 1

    if winner_counts:
        top_winner = max(winner_counts, key=winner_counts.get)
    else:
        top_winner = "N/A"

    return {
        "winner": top_winner,
        "winner_counts": winner_counts,
        "final": {},
        "iterations": iterations,
    }


def _simulate_group_stage(session: Session, matches: list[Match]) -> dict:
    group_matches = [m for m in matches if m.stage == "group"]
    standings = {}
    for m in group_matches:
        home_team = session.get(Team, m.home_team_id)
        away_team = session.get(Team, m.away_team_id)
        if not home_team or not away_team:
            continue
        group = m.group_name
        if group not in standings:
            standings[group] = {}
        for t in [home_team, away_team]:
            if t.name not in standings[group]:
                standings[group][t.name] = {"pts": 0, "gf": 0, "ga": 0}
        result = simulate_match(session, m, iterations=1)
        home_goals = round(result["predicted_home_score"])
        away_goals = round(result["predicted_away_score"])
        standings[group][home_team.name]["gf"] += home_goals
        standings[group][home_team.name]["ga"] += away_goals
        standings[group][away_team.name]["gf"] += away_goals
        standings[group][away_team.name]["ga"] += home_goals
        if home_goals > away_goals:
            standings[group][home_team.name]["pts"] += 3
        elif away_goals > home_goals:
            standings[group][away_team.name]["pts"] += 3
        else:
            standings[group][home_team.name]["pts"] += 1
            standings[group][away_team.name]["pts"] += 1
    return standings


def _get_knockout_teams(standings: dict) -> list[str]:
    qualified = []
    for group, teams in standings.items():
        sorted_teams = sorted(teams.items(), key=lambda x: (x[1]["pts"], x[1]["gf"] - x[1]["ga"]), reverse=True)
        qualified.extend([t[0] for t in sorted_teams[:2]])
    return qualified


def _simulate_knockout_stage(session: Session, matches: list[Match], qualified: list[str]) -> str:
    knockout = [m for m in matches if m.stage != "group"]
    remaining = list(qualified)
    for m in knockout:
        if len(remaining) < 2:
            break
        home_name = remaining.pop(0)
        away_name = remaining.pop(0)
        result = simulate_match(session, m, iterations=1)
        if result["predicted_home_score"] >= result["predicted_away_score"]:
            remaining.append(home_name)
        else:
            remaining.append(away_name)
    return remaining[0] if remaining else "N/A"


def save_prediction(session: Session, match_id: int, result: dict) -> Prediction:
    pred = Prediction(
        match_id=match_id,
        home_win_prob=result["home_win_prob"],
        draw_prob=result["draw_prob"],
        away_win_prob=result["away_win_prob"],
        predicted_home_score=result["predicted_home_score"],
        predicted_away_score=result["predicted_away_score"],
        over_2_5_prob=result["over_2_5_prob"],
        model_version="1.0.0",
        simulation_count=10000,
        created_at=datetime.now(),
    )
    session.add(pred)
    session.commit()
    session.refresh(pred)
    return pred
