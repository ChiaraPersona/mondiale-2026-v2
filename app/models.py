from datetime import date, datetime
from typing import Optional
from sqlmodel import Field, SQLModel


class Team(SQLModel, table=True):
    __tablename__ = "teams"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    fifa_code: str = Field(max_length=3)
    group_name: str = Field(max_length=1)
    confed: str
    fifa_rank: int
    fifa_points: Optional[float] = Field(default=None)
    tier: str = Field(default="mid_tier")
    wc_index: int = Field(default=50)
    coach: str = Field(default="")
    formation: str = Field(default="")
    flag_url: str = Field(default="")


class Player(SQLModel, table=True):
    __tablename__ = "players"
    id: Optional[int] = Field(default=None, primary_key=True)
    team_id: int = Field(foreign_key="teams.id", index=True)
    name: str = Field(index=True)
    role: str
    club: str = Field(default="")
    is_starter: bool = Field(default=False)
    is_captain: bool = Field(default=False)
    status: str = Field(default="Convocato")
    flag_url: str = Field(default="")


class PlayerStats(SQLModel, table=True):
    __tablename__ = "player_stats"
    id: Optional[int] = Field(default=None, primary_key=True)
    player_id: int = Field(foreign_key="players.id", index=True)
    season: str
    appearances: int = Field(default=0)
    starts: int = Field(default=0)
    goals: int = Field(default=0)
    assists: int = Field(default=0)
    avg_rating: float = Field(default=0.0)
    minutes: int = Field(default=0)
    yellow_cards: int = Field(default=0)
    red_cards: int = Field(default=0)
    sample_size: int = Field(default=0)
    source_url: str = Field(default="")


class TeamStats(SQLModel, table=True):
    __tablename__ = "team_stats"
    id: Optional[int] = Field(default=None, primary_key=True)
    team_id: int = Field(foreign_key="teams.id", index=True)
    match_date: date
    opponent: str
    score_home: int = Field(default=0)
    score_away: int = Field(default=0)
    is_home: bool = Field(default=True)
    xg_for: float = Field(default=0.0)
    xg_against: float = Field(default=0.0)
    possession: float = Field(default=50.0)
    shots_for: int = Field(default=0)
    shots_against: int = Field(default=0)
    shots_on_target_for: int = Field(default=0)
    shots_on_target_against: int = Field(default=0)
    corners_for: int = Field(default=0)
    corners_against: int = Field(default=0)
    yellow_cards: int = Field(default=0)
    red_cards: int = Field(default=0)
    fouls: int = Field(default=0)
    offsides: int = Field(default=0)
    source_url: str = Field(default="")


class Stadium(SQLModel, table=True):
    __tablename__ = "stadiums"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    city: str
    country: str
    capacity: int = Field(default=0)
    altitude: int = Field(default=0)
    avg_temp_june: float = Field(default=20.0)
    avg_humidity: float = Field(default=50.0)


class Match(SQLModel, table=True):
    __tablename__ = "matches"
    id: Optional[int] = Field(default=None, primary_key=True)
    home_team_id: int = Field(foreign_key="teams.id", index=True)
    away_team_id: int = Field(foreign_key="teams.id", index=True)
    match_date: datetime
    stage: str = Field(default="group")
    group_name: Optional[str] = Field(default=None, max_length=1)
    stadium_id: Optional[int] = Field(default=None, foreign_key="stadiums.id")
    home_score: Optional[int] = Field(default=None)
    away_score: Optional[int] = Field(default=None)
    status: str = Field(default="scheduled")
    source_url: str = Field(default="")


class MatchScorer(SQLModel, table=True):
    __tablename__ = "match_scorers"
    id: Optional[int] = Field(default=None, primary_key=True)
    match_id: int = Field(foreign_key="matches.id", index=True)
    player_id: int = Field(foreign_key="players.id")
    goals: int = Field(default=0)
    is_penalty: bool = Field(default=False)


class PsychologicalFactors(SQLModel, table=True):
    __tablename__ = "psychological_factors"
    id: Optional[int] = Field(default=None, primary_key=True)
    team_id: int = Field(foreign_key="teams.id", unique=True)
    motivation: int = Field(default=50)
    pressure: int = Field(default=50)
    emotional_moment: int = Field(default=0)
    note: str = Field(default="")


class Prediction(SQLModel, table=True):
    __tablename__ = "predictions"
    id: Optional[int] = Field(default=None, primary_key=True)
    match_id: int = Field(foreign_key="matches.id", index=True)
    home_win_prob: float = Field(default=0.0)
    draw_prob: float = Field(default=0.0)
    away_win_prob: float = Field(default=0.0)
    predicted_home_score: float = Field(default=0.0)
    predicted_away_score: float = Field(default=0.0)
    over_2_5_prob: float = Field(default=0.0)
    model_version: str = Field(default="1.0.0")
    simulation_count: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.now)


class ScrapeLog(SQLModel, table=True):
    __tablename__ = "scrape_log"
    id: Optional[int] = Field(default=None, primary_key=True)
    source: str
    status: str
    records_updated: int = Field(default=0)
    error_message: Optional[str] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.now)
