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
