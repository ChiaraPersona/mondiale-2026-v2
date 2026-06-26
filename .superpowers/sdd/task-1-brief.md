### Task 1: Project Scaffolding

**Files:**
- Create: `requirements.txt`
- Create: `run.py`
- Create: `app/__init__.py`
- Create: `app/config.py`
- Create: `app/router/__init__.py`
- Create: `app/services/__init__.py`
- Create: `tests/__init__.py`
- Create: `data/.gitkeep`

**Interfaces:**
- Produces: `app.config.Settings` class with `database_url: str = "sqlite:///mondiale.db"`, `scrape_interval_hours: int = 24`, `simulation_iterations: int = 10000`
- Produces: `run.py` entry point that calls `uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)`

- [ ] **Step 1: Create requirements.txt**

```txt
fastapi==0.115.6
uvicorn[standard]==0.34.0
sqlmodel==0.0.22
jinja2==3.1.4
httpx==0.28.1
beautifulsoup4==4.12.3
apscheduler==3.11.0
pytest==8.3.4
pytest-httpx==0.35.0
```

- [ ] **Step 2: Create app/__init__.py**

```python
```

- [ ] **Step 3: Create app/config.py**

```python
from dataclasses import dataclass, field


@dataclass
class Settings:
    database_url: str = "sqlite:///mondiale.db"
    scrape_interval_hours: int = 24
    simulation_iterations: int = 10000
    sources: dict = field(default_factory=lambda: {
        "diretta": "https://www.diretta.it",
        "fbref": "https://fbref.com",
        "fifa": "https://www.fifa.com",
        "transfermarkt": "https://www.transfermarkt.it",
        "open_meteo": "https://api.open-meteo.com/v1",
    })


settings = Settings()
```

- [ ] **Step 4: Create app/router/__init__.py**

```python
```

- [ ] **Step 5: Create app/services/__init__.py**

```python
```

- [ ] **Step 6: Create tests/__init__.py**

```python
```

- [ ] **Step 7: Create data/.gitkeep**

```python
```

- [ ] **Step 8: Create run.py**

```python
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
```

- [ ] **Step 9: Verify scaffolding**

Run: `python -c "from app.config import settings; print(settings.database_url)"`
Expected: `sqlite:///mondiale.db`

- [ ] **Step 10: Commit**

```bash
git add requirements.txt run.py app/__init__.py app/config.py app/router/__init__.py app/services/__init__.py tests/__init__.py data/.gitkeep
git commit -m "feat: project scaffolding with config and entry point"
```
