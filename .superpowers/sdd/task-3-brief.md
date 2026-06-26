### Task 3: Models

**Files:**
- Create: `app/models.py`
- Create: `tests/test_models.py`

**Interfaces:**
- Produces: `Team` model with fields: id (int PK), name (str), fifa_code (str), group_name (str), confed (str), fifa_rank (int), fifa_points (Optional[float]), tier (str), wc_index (int), coach (str), formation (str), flag_url (str)
- Produces: `Player` model with fields: id (int PK), team_id (int FK→teams), name (str), role (str), club (str), is_starter (bool default False), is_captain (bool default False), status (str default "Convocato"), flag_url (str)
- Produces: `PlayerStats` model with fields: id (int PK), player_id (int FK→players), season (str), appearances (int), starts (int), goals (int), assists (int), avg_rating (float), minutes (int), yellow_cards (int), red_cards (int), sample_size (int), source_url (str)
- Produces: `TeamStats` model with fields: id (int PK), team_id (int FK→teams), match_date (date), opponent (str), score_home (int), score_away (int), is_home (bool), xg_for (float), xg_against (float), possession (float), shots_for (int), shots_against (int), shots_on_target_for (int), shots_on_target_against (int), corners_for (int), corners_against (int), yellow_cards (int), red_cards (int), fouls (int), offsides (int), source_url (str)
- Produces: `Match` model with fields: id (int PK), home_team_id (int FK→teams), away_team_id (int FK→teams), match_date (datetime), stage (str), group_name (Optional[str]), stadium_id (Optional[int] FK→stadiums), home_score (Optional[int]), away_score (Optional[int]), status (str default "scheduled"), source_url (str)
- Produces: `MatchScorer` model with fields: id (int PK), match_id (int FK→matches), player_id (int FK→players), goals (int), is_penalty (bool default False)
- Produces: `Stadium` model with fields: id (int PK), name (str), city (str), country (str), capacity (int), altitude (int), avg_temp_june (float), avg_humidity (float)
- Produces: `PsychologicalFactors` model with fields: id (int PK), team_id (int FK→teams, unique), motivation (int), pressure (int), emotional_moment (int), note (str)
- Produces: `Prediction` model with fields: id (int PK), match_id (int FK→matches), home_win_prob (float), draw_prob (float), away_win_prob (float), predicted_home_score (float), predicted_away_score (float), over_2_5_prob (float), model_version (str), simulation_count (int), created_at (datetime)
- Produces: `ScrapeLog` model with fields: id (int PK), source (str), status (str), records_updated (int), error_message (Optional[str]), created_at (datetime)

- [ ] **Step 1: Write failing test for models**

Create `tests/test_models.py`:

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_models.py -v`
Expected: FAIL with "No module named 'app.models'"

- [ ] **Step 3: Create app/models.py**

```python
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
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_models.py -v`
Expected: PASS (10 tests)

- [ ] **Step 5: Commit**

```bash
git add app/models.py tests/test_models.py
git commit -m "feat: add all 10 SQLModel table definitions"
```
