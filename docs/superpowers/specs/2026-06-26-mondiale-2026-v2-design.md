# Design: Mondiale 2026 v2 — App di Previsione

**Data:** 2026-06-26
**Stato:** Approvato
**Stack:** Python 3.12+, FastAPI, SQLModel, SQLite, Jinja2, HTMX, Alpine.js, Tailwind CSS, APScheduler

---

## 1. Obiettivo

Rifacimento completo dell'app `ChiaraPersona/mondiale-2026` con:
- Raccolta dati completamente automatica (scraping da fonti pubbliche)
- Backend Python con database SQLite
- Motore di previsione probabilistico (Monte Carlo) con calibrazione automatica
- UI moderna server-side rendering con HTMX + Alpine.js
- Esecuzione interamente in locale

---

## 2. Architettura

```
mondiale-2026-v2/
├── app/
│   ├── main.py              # FastAPI app, startup, scheduler
│   ├── config.py            # Configurazioni (fonti, path, costanti)
│   ├── models.py            # SQLModel — tutte le tabelle
│   ├── database.py          # Connessione SQLite, sessioni
│   ├── router/
│   │   ├── pages.py         # Rotte per pagine HTML (Jinja2)
│   │   └── api.py           # Rotte API (per HTMX, JSON)
│   ├── services/
│   │   ├── scraper.py       # Raccolta dati da fonti esterne
│   │   ├── predictor.py     # Motore di previsione Monte Carlo
│   │   └── scheduler.py     # Job automatici (APScheduler)
│   ├── templates/           # Template Jinja2
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── teams.html
│   │   ├── team_detail.html
│   │   ├── players.html
│   │   ├── player_detail.html
│   │   ├── matches.html
│   │   ├── prediction.html
│   │   └── admin.html
│   └── static/              # CSS, JS, immagini
├── data/                    # Dati seed iniziali
├── requirements.txt
└── run.py                   # Entry point
```

**Processo singolo:** FastAPI + APScheduler nello stesso processo. All'avvio crea/aggiorna il DB SQLite, avvia lo scheduler, serve pagine HTML.

**Frontend:** Jinja2 template con HTMX per aggiornamenti parziali (no page reload) e Alpine.js per micro-interattività (dropdown, tab, modali). Tailwind CSS per styling.

**Database:** SQLite, file `mondiale.db` nella root. Zero configurazione.

---

## 3. Modello Dati

### Tabelle

**teams**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| name | str | Nome italiano |
| fifa_code | str | Codice FIFA 3 lettere |
| group_name | str | A-L |
| confed | str | UEFA, CONMEBOL, etc. |
| fifa_rank | int | |
| fifa_points | float | nullable |
| tier | str | favorite/contender/dark_horse/mid_tier/outsider |
| wc_index | int | 0-100 |
| coach | str | |
| formation | str | es. "4-3-3" |
| flag_url | str | |

**players**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| team_id | int FK → teams | |
| name | str | |
| role | str | Portiere/Difensore/Centrocampista/Attaccante |
| club | str | |
| is_starter | bool | |
| is_captain | bool | |
| status | str | Convocato/Probabile/Infortunato |
| flag_url | str | |

**player_stats**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| player_id | int FK → players | |
| season | str | es. "2025-26" |
| appearances | int | |
| starts | int | |
| goals | int | |
| assists | int | |
| avg_rating | float | |
| minutes | int | |
| yellow_cards | int | |
| red_cards | int | |
| sample_size | int | Numero partite nel campione |
| source_url | str | |

**team_stats** (una riga per partita giocata)
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| team_id | int FK → teams | |
| match_date | date | |
| opponent | str | |
| score_home | int | Gol fatti |
| score_away | int | Gol subiti |
| is_home | bool | |
| xg_for | float | |
| xg_against | float | |
| possession | float | % |
| shots_for | int | |
| shots_against | int | |
| shots_on_target_for | int | |
| shots_on_target_against | int | |
| corners_for | int | |
| corners_against | int | |
| yellow_cards | int | |
| red_cards | int | |
| fouls | int | |
| offsides | int | |
| source_url | str | |

**matches** (partite del mondiale)
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| home_team_id | int FK → teams | |
| away_team_id | int FK → teams | |
| match_date | datetime | |
| stage | str | group/round32/round16/quarter/semi/final |
| group_name | str | nullable (null per knockout) |
| stadium_id | int FK → stadiums | nullable |
| home_score | int | nullable (null se non giocata) |
| away_score | int | nullable |
| status | str | scheduled/live/finished |
| source_url | str | |

**match_scorers**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| match_id | int FK → matches | |
| player_id | int FK → players | |
| goals | int | |
| is_penalty | bool | |

**stadiums**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| name | str | |
| city | str | |
| country | str | USA/Canada/Mexico |
| capacity | int | |
| altitude | int | metri |
| avg_temp_june | float | |
| avg_humidity | float | |

**psychological_factors**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| team_id | int FK → teams | unique |
| motivation | int | 0-100 |
| pressure | int | 0-100 |
| emotional_moment | int | -10 a +10 |
| note | str | |

**predictions**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| match_id | int FK → matches | |
| home_win_prob | float | 0-1 |
| draw_prob | float | 0-1 |
| away_win_prob | float | 0-1 |
| predicted_home_score | float | |
| predicted_away_score | float | |
| over_2_5_prob | float | |
| model_version | str | |
| simulation_count | int | |
| created_at | datetime | |

**scrape_log**
| Colonna | Tipo | Note |
|---------|------|------|
| id | int PK | |
| source | str | |
| status | str | success/error |
| records_updated | int | |
| error_message | str | nullable |
| created_at | datetime | |

---

## 4. Pipeline Raccolta Dati

### Fonti

| Fonte | Dati raccolti | Metodo | Frequenza |
|-------|--------------|--------|-----------|
| Diretta.it | Statistiche giocatori, risultati | Scraping HTML | Ogni 24h |
| FBref | xG, possesso, tiri, falli | Scraping HTML | Ogni 24h |
| FIFA.com | Ranking, calendario | Scraping HTML | Ogni 24h |
| Transfermarkt | Rose, valori giocatori | Scraping HTML | Ogni 48h |
| Open-Meteo | Meteo stadi | API gratuita | Ogni 6h |

### Scheduler (APScheduler)

- `update_rankings()` — ogni 24h
- `update_team_stats()` — ogni 24h
- `update_players()` — ogni 24h
- `update_results()` — ogni 6h (durante il mondiale)
- `update_weather()` — ogni 6h
- `run_full_scrape()` — on-demand via UI admin

### Strategia anti-blocco
- User-agent rotante
- Delay random 2-5s tra richieste
- Cache risposte (ETag/Last-Modified)
- Rispetto robots.txt
- Retry con backoff esponenziale (max 3 tentativi)
- Se una fonte fallisce, logga e continua con dati esistenti

### Seed iniziale
I dati iniziali (squadre, giocatori, ranking, calendario) vengono importati dai file JS della bozza `ChiaraPersona/mondiale-2026` tramite uno script di migrazione one-shot.

---

## 5. Motore di Previsione

### Modello Monte Carlo

- **Iterazioni:** 10.000 per simulazione completa
- **Rumore:** Gaussiano calibrato sulla deviazione standard storica dei fattori
- **Output:** distribuzioni di probabilità, non singolo risultato

### Fattori e pesi

| Fattore | Peso iniziale | Fonte |
|---------|--------------|-------|
| Forza squadra (ranking + WC Index) | 25% | DB |
| Forma recente (ultime 15 partite, xG) | 25% | DB |
| Qualità giocatori (rating, gol) | 20% | DB |
| Fattori psicologici | 10% | DB |
| Vantaggio campo (stadio, meteo, altitudine) | 10% | DB |
| Storico (precedenti, pedigree) | 5% | Statico |
| Quote mercato | 5% | Opzionale (se disponibili) |

### Calcolo forza squadra per singola partita

```
strength = (
    ranking_score * 0.25 +
    form_score * 0.25 +
    player_quality_score * 0.20 +
    psychology_score * 0.10 +
    home_advantage * 0.10 +
    historical_score * 0.05 +
    market_score * 0.05
) + noise(σ=0.08)
```

### Calibrazione automatica

- Dopo ogni partita reale giocata, calcola Brier score tra previsione e risultato
- Ogni 10 partite, ottimizza i pesi con grid search per minimizzare Brier score cumulativo
- I nuovi pesi si applicano alle simulazioni successive

### Output

- **Match:** probabilità 1/X/2, over/under 2.5, predicted score, distribuzione gol
- **Squadra:** probabilità passaggio girone, quarti, semi, finale, vittoria
- **Marcatori:** classifica capocannonieri prevista con gol attesi
- **Bracket:** albero interattivo con probabilità per ogni ramo

---

## 6. UI e Pagine

### Stack frontend
- **Jinja2** — template server-side
- **HTMX** — aggiornamenti parziali senza page reload
- **Alpine.js** — micro-interattività (dropdown, tab, modali)
- **Tailwind CSS** — styling utility-first, responsive

### Pagine

| Rotta | Pagina | Descrizione |
|-------|--------|-------------|
| `/` | Home | Dashboard: prossime partite, ultimi risultati, top previsioni |
| `/teams` | Squadre | Lista 48 squadre per girone, filtri, ricerca |
| `/teams/{id}` | Dettaglio squadra | Rosa, formazione, statistiche, ranking, psicologia |
| `/players` | Giocatori | Lista con filtri (squadra, ruolo, club), ricerca |
| `/players/{id}` | Dettaglio giocatore | Statistiche, rating, storico |
| `/matches` | Partite | Calendario completo, risultati, filtri per fase/girone |
| `/matches/{id}` | Dettaglio partita | Statistiche, marcatori, previsione |
| `/prediction` | Previsioni | Bracket interattivo, simulazione, probabilità |
| `/admin` | Admin | Stato scraping, log, forza aggiornamento |

### Componenti UI

- `match-card` — card partita con probabilità 1/X/2
- `bracket-tree` — albero bracket navigabile
- `team-badge` — bandiera + nome squadra
- `player-row` — riga giocatore con rating
- `prob-bar` — barra di probabilità animata
- `sparkline` — mini-grafico forma recente (SVG inline)

### Flusso HTMX

- Clic "Simula" → `POST /api/simulate` → sostituisce bracket
- Filtro squadre → `GET /api/teams?group=A` → sostituisce tabella
- Aggiorna dati → `POST /api/scrape/run` → progress bar → refresh

---

## 7. API Endpoints

### Pages (HTML)
- `GET /` — home
- `GET /teams` — lista squadre
- `GET /teams/{id}` — dettaglio squadra
- `GET /players` — lista giocatori
- `GET /players/{id}` — dettaglio giocatore
- `GET /matches` — calendario
- `GET /matches/{id}` — dettaglio partita
- `GET /prediction` — pagina previsioni
- `GET /admin` — pannello admin

### API (JSON/HTML partials)
- `GET /api/teams?group=&search=` — JSON/HTML
- `GET /api/players?team_id=&role=&search=` — JSON/HTML
- `GET /api/matches?stage=&group=` — JSON/HTML
- `POST /api/simulate` — esegue simulazione Monte Carlo, restituisce HTML bracket
- `GET /api/predictions/{match_id}` — JSON previsione
- `POST /api/scrape/run` — avvia scraping manuale
- `GET /api/scrape/status` — stato scraping corrente
- `GET /api/scrape/logs` — ultimi log

---

## 8. Testing

- **Unit test:** `pytest` per services (predictor, scraper — con mock HTTP)
- **Integration test:** `pytest` + `httpx.AsyncClient` per API routes con DB in-memory
- **Test del modello:** validazione Brier score su partite già giocate
- **Copertura target:** >80% sui services, >60% sulle routes

---

## 9. Avvio locale

```bash
pip install -r requirements.txt
python run.py
# Apre http://localhost:8000
```

Primo avvio: crea DB, esegue seed iniziale, avvia scheduler, apre browser.

---

## 10. Dipendenze principali

```
fastapi
uvicorn
sqlmodel
jinja2
httpx
beautifulsoup4
apscheduler
pytest
pytest-httpx
```

---

## 11. Cosa NON includiamo (YAGNI)

- Autenticazione/utenti (app locale)
- Mobile app
- Notifiche push
- Multi-lingua (solo italiano per ora)
- Deploy cloud (solo locale)
- Scommesse reali / integrazione bookmaker
- Real-time WebSocket (HTMX polling è sufficiente)
