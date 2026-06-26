from datetime import datetime
from sqlmodel import Session
from app.models import Team, Stadium, Match


TEAMS_DATA = [
    # Group A
    {"name": "Messico", "fifa_code": "MEX", "group_name": "A", "confed": "CONCACAF", "fifa_rank": 15, "tier": "mid_tier", "wc_index": 72, "coach": "Javier Aguirre", "formation": "4-3-3"},
    {"name": "Canada", "fifa_code": "CAN", "group_name": "A", "confed": "CONCACAF", "fifa_rank": 31, "tier": "mid_tier", "wc_index": 65, "coach": "Jesse Marsch", "formation": "4-4-2"},
    {"name": "Repubblica Ceca", "fifa_code": "CZE", "group_name": "A", "confed": "UEFA", "fifa_rank": 35, "tier": "mid_tier", "wc_index": 62, "coach": "Ivan Hasek", "formation": "3-5-2"},
    {"name": "Sudafrica", "fifa_code": "RSA", "group_name": "A", "confed": "CAF", "fifa_rank": 58, "tier": "outsider", "wc_index": 48, "coach": "Hugo Broos", "formation": "4-2-3-1"},
    # Group B
    {"name": "Francia", "fifa_code": "FRA", "group_name": "B", "confed": "UEFA", "fifa_rank": 2, "tier": "favorite", "wc_index": 92, "coach": "Didier Deschamps", "formation": "4-2-3-1"},
    {"name": "Iraq", "fifa_code": "IRQ", "group_name": "B", "confed": "AFC", "fifa_rank": 56, "tier": "outsider", "wc_index": 42, "coach": "Jesus Casas", "formation": "4-3-3"},
    {"name": "Svezia", "fifa_code": "SWE", "group_name": "B", "confed": "UEFA", "fifa_rank": 27, "tier": "mid_tier", "wc_index": 68, "coach": "Jon Dahl Tomasson", "formation": "4-4-2"},
    {"name": "Tunisia", "fifa_code": "TUN", "group_name": "B", "confed": "CAF", "fifa_rank": 41, "tier": "outsider", "wc_index": 52, "coach": "Faouzi Benzarti", "formation": "4-3-3"},
    # Group C
    {"name": "Argentina", "fifa_code": "ARG", "group_name": "C", "confed": "CONMEBOL", "fifa_rank": 1, "tier": "favorite", "wc_index": 95, "coach": "Lionel Scaloni", "formation": "4-3-3"},
    {"name": "Austria", "fifa_code": "AUT", "group_name": "C", "confed": "UEFA", "fifa_rank": 22, "tier": "mid_tier", "wc_index": 70, "coach": "Ralf Rangnick", "formation": "4-2-3-1"},
    {"name": "Scozia", "fifa_code": "SCO", "group_name": "C", "confed": "UEFA", "fifa_rank": 39, "tier": "mid_tier", "wc_index": 58, "coach": "Steve Clarke", "formation": "3-4-3"},
    {"name": "Marocco", "fifa_code": "MAR", "group_name": "C", "confed": "CAF", "fifa_rank": 13, "tier": "dark_horse", "wc_index": 76, "coach": "Walid Regragui", "formation": "4-3-3"},
    # Group D
    {"name": "Brasile", "fifa_code": "BRA", "group_name": "D", "confed": "CONMEBOL", "fifa_rank": 5, "tier": "favorite", "wc_index": 90, "coach": "Dorival Junior", "formation": "4-2-3-1"},
    {"name": "Haiti", "fifa_code": "HAI", "group_name": "D", "confed": "CONCACAF", "fifa_rank": 86, "tier": "outsider", "wc_index": 30, "coach": "Sebastien Migne", "formation": "4-4-2"},
    {"name": "Giordania", "fifa_code": "JOR", "group_name": "D", "confed": "AFC", "fifa_rank": 68, "tier": "outsider", "wc_index": 38, "coach": "Hussein Ammouta", "formation": "4-4-2"},
    {"name": "Algeria", "fifa_code": "ALG", "group_name": "D", "confed": "CAF", "fifa_rank": 37, "tier": "mid_tier", "wc_index": 55, "coach": "Vladimir Petkovic", "formation": "4-3-3"},
    # Group E
    {"name": "Inghilterra", "fifa_code": "ENG", "group_name": "E", "confed": "UEFA", "fifa_rank": 4, "tier": "favorite", "wc_index": 91, "coach": "Thomas Tuchel", "formation": "4-2-3-1"},
    {"name": "Ghana", "fifa_code": "GHA", "group_name": "E", "confed": "CAF", "fifa_rank": 64, "tier": "outsider", "wc_index": 45, "coach": "Otto Addo", "formation": "4-3-3"},
    {"name": "Norvegia", "fifa_code": "NOR", "group_name": "E", "confed": "UEFA", "fifa_rank": 43, "tier": "dark_horse", "wc_index": 60, "coach": "Stale Solbakken", "formation": "4-3-3"},
    {"name": "Senegal", "fifa_code": "SEN", "group_name": "E", "confed": "CAF", "fifa_rank": 18, "tier": "dark_horse", "wc_index": 73, "coach": "Pape Thiaw", "formation": "4-3-3"},
    # Group F
    {"name": "Portogallo", "fifa_code": "POR", "group_name": "F", "confed": "UEFA", "fifa_rank": 6, "tier": "contender", "wc_index": 88, "coach": "Roberto Martinez", "formation": "4-3-3"},
    {"name": "Uzbekistan", "fifa_code": "UZB", "group_name": "F", "confed": "AFC", "fifa_rank": 60, "tier": "outsider", "wc_index": 40, "coach": "Timur Kapadze", "formation": "4-4-2"},
    {"name": "Turchia", "fifa_code": "TUR", "group_name": "F", "confed": "UEFA", "fifa_rank": 28, "tier": "mid_tier", "wc_index": 66, "coach": "Vincenzo Montella", "formation": "4-2-3-1"},
    {"name": "Paraguay", "fifa_code": "PAR", "group_name": "F", "confed": "CONMEBOL", "fifa_rank": 48, "tier": "outsider", "wc_index": 50, "coach": "Gustavo Alfaro", "formation": "4-4-2"},
    # Group G
    {"name": "Germania", "fifa_code": "GER", "group_name": "G", "confed": "UEFA", "fifa_rank": 11, "tier": "contender", "wc_index": 84, "coach": "Julian Nagelsmann", "formation": "4-2-3-1"},
    {"name": "Costa d'Avorio", "fifa_code": "CIV", "group_name": "G", "confed": "CAF", "fifa_rank": 38, "tier": "mid_tier", "wc_index": 56, "coach": "Emerse Fae", "formation": "4-3-3"},
    {"name": "Ecuador", "fifa_code": "ECU", "group_name": "G", "confed": "CONMEBOL", "fifa_rank": 24, "tier": "mid_tier", "wc_index": 64, "coach": "Sebastian Beccacece", "formation": "4-4-2"},
    {"name": "Curacao", "fifa_code": "CUW", "group_name": "G", "confed": "CONCACAF", "fifa_rank": 90, "tier": "outsider", "wc_index": 28, "coach": "Dick Advocaat", "formation": "4-3-3"},
    # Group H
    {"name": "Spagna", "fifa_code": "ESP", "group_name": "H", "confed": "UEFA", "fifa_rank": 3, "tier": "favorite", "wc_index": 93, "coach": "Luis de la Fuente", "formation": "4-3-3"},
    {"name": "Arabia Saudita", "fifa_code": "KSA", "group_name": "H", "confed": "AFC", "fifa_rank": 53, "tier": "outsider", "wc_index": 44, "coach": "Roberto Mancini", "formation": "4-3-3"},
    {"name": "Svizzera", "fifa_code": "SUI", "group_name": "H", "confed": "UEFA", "fifa_rank": 19, "tier": "mid_tier", "wc_index": 69, "coach": "Murat Yakin", "formation": "3-4-3"},
    {"name": "Bosnia ed Erzegovina", "fifa_code": "BIH", "group_name": "H", "confed": "UEFA", "fifa_rank": 62, "tier": "outsider", "wc_index": 46, "coach": "Sergej Barbarez", "formation": "4-4-2"},
    # Group I
    {"name": "Olanda", "fifa_code": "NED", "group_name": "I", "confed": "UEFA", "fifa_rank": 7, "tier": "contender", "wc_index": 86, "coach": "Ronald Koeman", "formation": "4-3-3"},
    {"name": "Corea del Sud", "fifa_code": "KOR", "group_name": "I", "confed": "AFC", "fifa_rank": 23, "tier": "mid_tier", "wc_index": 67, "coach": "Hong Myung-bo", "formation": "4-4-2"},
    {"name": "Polonia", "fifa_code": "POL", "group_name": "I", "confed": "UEFA", "fifa_rank": 30, "tier": "mid_tier", "wc_index": 63, "coach": "Michal Probierz", "formation": "3-5-2"},
    {"name": "Giappone", "fifa_code": "JPN", "group_name": "I", "confed": "AFC", "fifa_rank": 16, "tier": "dark_horse", "wc_index": 74, "coach": "Hajime Moriyasu", "formation": "3-4-2-1"},
    # Group J
    {"name": "Belgio", "fifa_code": "BEL", "group_name": "J", "confed": "UEFA", "fifa_rank": 8, "tier": "contender", "wc_index": 82, "coach": "Rudi Garcia", "formation": "4-2-3-1"},
    {"name": "Iran", "fifa_code": "IRN", "group_name": "J", "confed": "AFC", "fifa_rank": 21, "tier": "mid_tier", "wc_index": 63, "coach": "Amir Ghalenoei", "formation": "4-4-2"},
    {"name": "Colombia", "fifa_code": "COL", "group_name": "J", "confed": "CONMEBOL", "fifa_rank": 12, "tier": "dark_horse", "wc_index": 78, "coach": "Nestor Lorenzo", "formation": "4-3-3"},
    {"name": "RD Congo", "fifa_code": "COD", "group_name": "J", "confed": "CAF", "fifa_rank": 61, "tier": "outsider", "wc_index": 43, "coach": "Sebastien Desabre", "formation": "4-4-2"},
    # Group K
    {"name": "Uruguay", "fifa_code": "URU", "group_name": "K", "confed": "CONMEBOL", "fifa_rank": 14, "tier": "dark_horse", "wc_index": 77, "coach": "Marcelo Bielsa", "formation": "4-3-3"},
    {"name": "Capo Verde", "fifa_code": "CPV", "group_name": "K", "confed": "CAF", "fifa_rank": 72, "tier": "outsider", "wc_index": 36, "coach": "Bubista", "formation": "4-3-3"},
    {"name": "Panama", "fifa_code": "PAN", "group_name": "K", "confed": "CONCACAF", "fifa_rank": 55, "tier": "outsider", "wc_index": 38, "coach": "Thomas Christiansen", "formation": "4-4-2"},
    {"name": "Croazia", "fifa_code": "CRO", "group_name": "K", "confed": "UEFA", "fifa_rank": 9, "tier": "contender", "wc_index": 83, "coach": "Zlatko Dalic", "formation": "4-3-3"},
    # Group L
    {"name": "USA", "fifa_code": "USA", "group_name": "L", "confed": "CONCACAF", "fifa_rank": 17, "tier": "dark_horse", "wc_index": 75, "coach": "Mauricio Pochettino", "formation": "4-3-3"},
    {"name": "Australia", "fifa_code": "AUS", "group_name": "L", "confed": "AFC", "fifa_rank": 26, "tier": "mid_tier", "wc_index": 61, "coach": "Tony Popovic", "formation": "4-4-2"},
    {"name": "Nuova Zelanda", "fifa_code": "NZL", "group_name": "L", "confed": "OFC", "fifa_rank": 89, "tier": "outsider", "wc_index": 32, "coach": "Darren Bazeley", "formation": "4-4-2"},
    {"name": "Egitto", "fifa_code": "EGY", "group_name": "L", "confed": "CAF", "fifa_rank": 33, "tier": "mid_tier", "wc_index": 60, "coach": "Hossam Hassan", "formation": "4-3-3"},
]


STADIUMS_DATA = [
    {"name": "Estadio Azteca", "city": "Citta del Messico", "country": "Messico", "capacity": 87523, "altitude": 2200, "avg_temp_june": 19.0, "avg_humidity": 55.0},
    {"name": "Estadio BBVA", "city": "Monterrey", "country": "Messico", "capacity": 53500, "altitude": 537, "avg_temp_june": 28.0, "avg_humidity": 60.0},
    {"name": "Estadio Akron", "city": "Guadalajara", "country": "Messico", "capacity": 48100, "altitude": 1566, "avg_temp_june": 25.0, "avg_humidity": 50.0},
    {"name": "MetLife Stadium", "city": "East Rutherford", "country": "USA", "capacity": 82500, "altitude": 3, "avg_temp_june": 24.5, "avg_humidity": 65.0},
    {"name": "AT&T Stadium", "city": "Arlington", "country": "USA", "capacity": 80000, "altitude": 180, "avg_temp_june": 30.0, "avg_humidity": 60.0},
    {"name": "Arrowhead Stadium", "city": "Kansas City", "country": "USA", "capacity": 76416, "altitude": 277, "avg_temp_june": 26.0, "avg_humidity": 68.0},
    {"name": "NRG Stadium", "city": "Houston", "country": "USA", "capacity": 72220, "altitude": 13, "avg_temp_june": 30.0, "avg_humidity": 70.0},
    {"name": "Mercedes-Benz Stadium", "city": "Atlanta", "country": "USA", "capacity": 71000, "altitude": 320, "avg_temp_june": 27.0, "avg_humidity": 68.0},
    {"name": "SoFi Stadium", "city": "Inglewood", "country": "USA", "capacity": 70240, "altitude": 38, "avg_temp_june": 22.0, "avg_humidity": 65.0},
    {"name": "Lincoln Financial Field", "city": "Philadelphia", "country": "USA", "capacity": 67594, "altitude": 12, "avg_temp_june": 25.0, "avg_humidity": 63.0},
    {"name": "Lumen Field", "city": "Seattle", "country": "USA", "capacity": 68740, "altitude": 50, "avg_temp_june": 18.0, "avg_humidity": 70.0},
    {"name": "Levi's Stadium", "city": "Santa Clara", "country": "USA", "capacity": 68500, "altitude": 5, "avg_temp_june": 22.0, "avg_humidity": 60.0},
    {"name": "Gillette Stadium", "city": "Foxborough", "country": "USA", "capacity": 65878, "altitude": 80, "avg_temp_june": 22.0, "avg_humidity": 65.0},
    {"name": "Hard Rock Stadium", "city": "Miami Gardens", "country": "USA", "capacity": 65326, "altitude": 2, "avg_temp_june": 28.0, "avg_humidity": 75.0},
    {"name": "BMO Field", "city": "Toronto", "country": "Canada", "capacity": 45000, "altitude": 76, "avg_temp_june": 22.0, "avg_humidity": 65.0},
    {"name": "BC Place", "city": "Vancouver", "country": "Canada", "capacity": 54320, "altitude": 2, "avg_temp_june": 18.0, "avg_humidity": 70.0},
]


MATCHES_DATA = [
    # Group A
    {"home": "Messico", "away": "Sudafrica", "date": "2026-06-11 20:00", "stage": "group", "group_name": "A", "stadium": "Estadio Azteca"},
    {"home": "Canada", "away": "Repubblica Ceca", "date": "2026-06-12 17:00", "stage": "group", "group_name": "A", "stadium": "BMO Field"},
    {"home": "Messico", "away": "Repubblica Ceca", "date": "2026-06-16 20:00", "stage": "group", "group_name": "A", "stadium": "Estadio BBVA"},
    {"home": "Sudafrica", "away": "Canada", "date": "2026-06-17 17:00", "stage": "group", "group_name": "A", "stadium": "BC Place"},
    {"home": "Canada", "away": "Messico", "date": "2026-06-22 20:00", "stage": "group", "group_name": "A", "stadium": "Estadio Azteca"},
    {"home": "Repubblica Ceca", "away": "Sudafrica", "date": "2026-06-22 20:00", "stage": "group", "group_name": "A", "stadium": "Estadio Akron"},
    # Group B
    {"home": "Francia", "away": "Iraq", "date": "2026-06-12 20:00", "stage": "group", "group_name": "B", "stadium": "SoFi Stadium"},
    {"home": "Svezia", "away": "Tunisia", "date": "2026-06-13 14:00", "stage": "group", "group_name": "B", "stadium": "Levi's Stadium"},
    {"home": "Francia", "away": "Svezia", "date": "2026-06-17 20:00", "stage": "group", "group_name": "B", "stadium": "Lumen Field"},
    {"home": "Iraq", "away": "Tunisia", "date": "2026-06-18 14:00", "stage": "group", "group_name": "B", "stadium": "BC Place"},
    {"home": "Tunisia", "away": "Francia", "date": "2026-06-23 20:00", "stage": "group", "group_name": "B", "stadium": "SoFi Stadium"},
    {"home": "Iraq", "away": "Svezia", "date": "2026-06-23 20:00", "stage": "group", "group_name": "B", "stadium": "Levi's Stadium"},
    # Group C
    {"home": "Argentina", "away": "Austria", "date": "2026-06-13 20:00", "stage": "group", "group_name": "C", "stadium": "MetLife Stadium"},
    {"home": "Scozia", "away": "Marocco", "date": "2026-06-14 14:00", "stage": "group", "group_name": "C", "stadium": "Gillette Stadium"},
    {"home": "Argentina", "away": "Scozia", "date": "2026-06-18 20:00", "stage": "group", "group_name": "C", "stadium": "AT&T Stadium"},
    {"home": "Austria", "away": "Marocco", "date": "2026-06-19 14:00", "stage": "group", "group_name": "C", "stadium": "NRG Stadium"},
    {"home": "Marocco", "away": "Argentina", "date": "2026-06-24 20:00", "stage": "group", "group_name": "C", "stadium": "MetLife Stadium"},
    {"home": "Austria", "away": "Scozia", "date": "2026-06-24 20:00", "stage": "group", "group_name": "C", "stadium": "Gillette Stadium"},
    # Group D
    {"home": "Brasile", "away": "Haiti", "date": "2026-06-14 20:00", "stage": "group", "group_name": "D", "stadium": "Hard Rock Stadium"},
    {"home": "Giordania", "away": "Algeria", "date": "2026-06-15 14:00", "stage": "group", "group_name": "D", "stadium": "Lincoln Financial Field"},
    {"home": "Brasile", "away": "Giordania", "date": "2026-06-19 20:00", "stage": "group", "group_name": "D", "stadium": "Mercedes-Benz Stadium"},
    {"home": "Haiti", "away": "Algeria", "date": "2026-06-20 14:00", "stage": "group", "group_name": "D", "stadium": "Arrowhead Stadium"},
    {"home": "Algeria", "away": "Brasile", "date": "2026-06-25 20:00", "stage": "group", "group_name": "D", "stadium": "Hard Rock Stadium"},
    {"home": "Haiti", "away": "Giordania", "date": "2026-06-25 20:00", "stage": "group", "group_name": "D", "stadium": "Lincoln Financial Field"},
    # Group E
    {"home": "Inghilterra", "away": "Ghana", "date": "2026-06-15 20:00", "stage": "group", "group_name": "E", "stadium": "MetLife Stadium"},
    {"home": "Norvegia", "away": "Senegal", "date": "2026-06-16 14:00", "stage": "group", "group_name": "E", "stadium": "AT&T Stadium"},
    {"home": "Inghilterra", "away": "Norvegia", "date": "2026-06-20 20:00", "stage": "group", "group_name": "E", "stadium": "SoFi Stadium"},
    {"home": "Ghana", "away": "Senegal", "date": "2026-06-21 14:00", "stage": "group", "group_name": "E", "stadium": "Levi's Stadium"},
    {"home": "Senegal", "away": "Inghilterra", "date": "2026-06-26 20:00", "stage": "group", "group_name": "E", "stadium": "MetLife Stadium"},
    {"home": "Ghana", "away": "Norvegia", "date": "2026-06-26 20:00", "stage": "group", "group_name": "E", "stadium": "AT&T Stadium"},
    # Group F
    {"home": "Portogallo", "away": "Uzbekistan", "date": "2026-06-16 20:00", "stage": "group", "group_name": "F", "stadium": "Lumen Field"},
    {"home": "Turchia", "away": "Paraguay", "date": "2026-06-17 14:00", "stage": "group", "group_name": "F", "stadium": "BC Place"},
    {"home": "Portogallo", "away": "Turchia", "date": "2026-06-21 20:00", "stage": "group", "group_name": "F", "stadium": "NRG Stadium"},
    {"home": "Uzbekistan", "away": "Paraguay", "date": "2026-06-22 14:00", "stage": "group", "group_name": "F", "stadium": "Arrowhead Stadium"},
    {"home": "Paraguay", "away": "Portogallo", "date": "2026-06-27 20:00", "stage": "group", "group_name": "F", "stadium": "Lumen Field"},
    {"home": "Uzbekistan", "away": "Turchia", "date": "2026-06-27 20:00", "stage": "group", "group_name": "F", "stadium": "BC Place"},
    # Group G
    {"home": "Germania", "away": "Costa d'Avorio", "date": "2026-06-17 20:00", "stage": "group", "group_name": "G", "stadium": "Mercedes-Benz Stadium"},
    {"home": "Ecuador", "away": "Curacao", "date": "2026-06-18 14:00", "stage": "group", "group_name": "G", "stadium": "Hard Rock Stadium"},
    {"home": "Germania", "away": "Ecuador", "date": "2026-06-22 20:00", "stage": "group", "group_name": "G", "stadium": "Gillette Stadium"},
    {"home": "Costa d'Avorio", "away": "Curacao", "date": "2026-06-23 14:00", "stage": "group", "group_name": "G", "stadium": "Lincoln Financial Field"},
    {"home": "Curacao", "away": "Germania", "date": "2026-06-28 20:00", "stage": "group", "group_name": "G", "stadium": "Mercedes-Benz Stadium"},
    {"home": "Costa d'Avorio", "away": "Ecuador", "date": "2026-06-28 20:00", "stage": "group", "group_name": "G", "stadium": "Hard Rock Stadium"},
    # Group H
    {"home": "Spagna", "away": "Arabia Saudita", "date": "2026-06-18 20:00", "stage": "group", "group_name": "H", "stadium": "AT&T Stadium"},
    {"home": "Svizzera", "away": "Bosnia ed Erzegovina", "date": "2026-06-19 14:00", "stage": "group", "group_name": "H", "stadium": "Arrowhead Stadium"},
    {"home": "Spagna", "away": "Svizzera", "date": "2026-06-23 20:00", "stage": "group", "group_name": "H", "stadium": "SoFi Stadium"},
    {"home": "Arabia Saudita", "away": "Bosnia ed Erzegovina", "date": "2026-06-24 14:00", "stage": "group", "group_name": "H", "stadium": "Levi's Stadium"},
    {"home": "Bosnia ed Erzegovina", "away": "Spagna", "date": "2026-06-29 20:00", "stage": "group", "group_name": "H", "stadium": "AT&T Stadium"},
    {"home": "Arabia Saudita", "away": "Svizzera", "date": "2026-06-29 20:00", "stage": "group", "group_name": "H", "stadium": "Arrowhead Stadium"},
    # Group I
    {"home": "Olanda", "away": "Corea del Sud", "date": "2026-06-19 20:00", "stage": "group", "group_name": "I", "stadium": "NRG Stadium"},
    {"home": "Polonia", "away": "Giappone", "date": "2026-06-20 14:00", "stage": "group", "group_name": "I", "stadium": "Lumen Field"},
    {"home": "Olanda", "away": "Polonia", "date": "2026-06-24 20:00", "stage": "group", "group_name": "I", "stadium": "MetLife Stadium"},
    {"home": "Corea del Sud", "away": "Giappone", "date": "2026-06-25 14:00", "stage": "group", "group_name": "I", "stadium": "Gillette Stadium"},
    {"home": "Giappone", "away": "Olanda", "date": "2026-06-30 20:00", "stage": "group", "group_name": "I", "stadium": "NRG Stadium"},
    {"home": "Corea del Sud", "away": "Polonia", "date": "2026-06-30 20:00", "stage": "group", "group_name": "I", "stadium": "Lumen Field"},
    # Group J
    {"home": "Belgio", "away": "Iran", "date": "2026-06-20 20:00", "stage": "group", "group_name": "J", "stadium": "BC Place"},
    {"home": "Colombia", "away": "RD Congo", "date": "2026-06-21 14:00", "stage": "group", "group_name": "J", "stadium": "Mercedes-Benz Stadium"},
    {"home": "Belgio", "away": "Colombia", "date": "2026-06-25 20:00", "stage": "group", "group_name": "J", "stadium": "AT&T Stadium"},
    {"home": "Iran", "away": "RD Congo", "date": "2026-06-26 14:00", "stage": "group", "group_name": "J", "stadium": "Hard Rock Stadium"},
    {"home": "RD Congo", "away": "Belgio", "date": "2026-07-01 20:00", "stage": "group", "group_name": "J", "stadium": "BC Place"},
    {"home": "Iran", "away": "Colombia", "date": "2026-07-01 20:00", "stage": "group", "group_name": "J", "stadium": "Mercedes-Benz Stadium"},
    # Group K
    {"home": "Uruguay", "away": "Capo Verde", "date": "2026-06-21 20:00", "stage": "group", "group_name": "K", "stadium": "SoFi Stadium"},
    {"home": "Panama", "away": "Croazia", "date": "2026-06-22 14:00", "stage": "group", "group_name": "K", "stadium": "Levi's Stadium"},
    {"home": "Uruguay", "away": "Panama", "date": "2026-06-26 20:00", "stage": "group", "group_name": "K", "stadium": "NRG Stadium"},
    {"home": "Capo Verde", "away": "Croazia", "date": "2026-06-27 14:00", "stage": "group", "group_name": "K", "stadium": "Arrowhead Stadium"},
    {"home": "Croazia", "away": "Uruguay", "date": "2026-07-02 20:00", "stage": "group", "group_name": "K", "stadium": "SoFi Stadium"},
    {"home": "Capo Verde", "away": "Panama", "date": "2026-07-02 20:00", "stage": "group", "group_name": "K", "stadium": "Levi's Stadium"},
    # Group L
    {"home": "USA", "away": "Australia", "date": "2026-06-22 20:00", "stage": "group", "group_name": "L", "stadium": "Lincoln Financial Field"},
    {"home": "Nuova Zelanda", "away": "Egitto", "date": "2026-06-23 14:00", "stage": "group", "group_name": "L", "stadium": "Gillette Stadium"},
    {"home": "USA", "away": "Nuova Zelanda", "date": "2026-06-27 20:00", "stage": "group", "group_name": "L", "stadium": "MetLife Stadium"},
    {"home": "Australia", "away": "Egitto", "date": "2026-06-28 14:00", "stage": "group", "group_name": "L", "stadium": "AT&T Stadium"},
    {"home": "Egitto", "away": "USA", "date": "2026-07-03 20:00", "stage": "group", "group_name": "L", "stadium": "Lincoln Financial Field"},
    {"home": "Australia", "away": "Nuova Zelanda", "date": "2026-07-03 20:00", "stage": "group", "group_name": "L", "stadium": "Gillette Stadium"},
    # Round of 32
    {"home": "1A", "away": "3CDEF", "date": "2026-07-05 14:00", "stage": "round32", "group_name": None, "stadium": "SoFi Stadium"},
    {"home": "1C", "away": "2D", "date": "2026-07-05 18:00", "stage": "round32", "group_name": None, "stadium": "MetLife Stadium"},
    {"home": "1E", "away": "2F", "date": "2026-07-05 21:00", "stage": "round32", "group_name": None, "stadium": "AT&T Stadium"},
    {"home": "1G", "away": "2H", "date": "2026-07-06 14:00", "stage": "round32", "group_name": None, "stadium": "NRG Stadium"},
    {"home": "1I", "away": "2J", "date": "2026-07-06 18:00", "stage": "round32", "group_name": None, "stadium": "Mercedes-Benz Stadium"},
    {"home": "1K", "away": "2L", "date": "2026-07-06 21:00", "stage": "round32", "group_name": None, "stadium": "Lumen Field"},
    {"home": "1B", "away": "3ACDE", "date": "2026-07-07 14:00", "stage": "round32", "group_name": None, "stadium": "Hard Rock Stadium"},
    {"home": "1D", "away": "2C", "date": "2026-07-07 18:00", "stage": "round32", "group_name": None, "stadium": "Levi's Stadium"},
    {"home": "1F", "away": "2E", "date": "2026-07-07 21:00", "stage": "round32", "group_name": None, "stadium": "BC Place"},
    {"home": "1H", "away": "2G", "date": "2026-07-08 14:00", "stage": "round32", "group_name": None, "stadium": "Gillette Stadium"},
    {"home": "1J", "away": "2I", "date": "2026-07-08 18:00", "stage": "round32", "group_name": None, "stadium": "Arrowhead Stadium"},
    {"home": "1L", "away": "2K", "date": "2026-07-08 21:00", "stage": "round32", "group_name": None, "stadium": "Lincoln Financial Field"},
    {"home": "2A", "away": "2B", "date": "2026-07-09 14:00", "stage": "round32", "group_name": None, "stadium": "Estadio Azteca"},
    {"home": "3ABEF", "away": "3CDGI", "date": "2026-07-09 18:00", "stage": "round32", "group_name": None, "stadium": "Estadio BBVA"},
    {"home": "3HJKL", "away": "3ABEF", "date": "2026-07-09 21:00", "stage": "round32", "group_name": None, "stadium": "Estadio Akron"},
    {"home": "2I", "away": "2J", "date": "2026-07-10 14:00", "stage": "round32", "group_name": None, "stadium": "BMO Field"},
    # Round of 16
    {"home": "W49", "away": "W50", "date": "2026-07-11 14:00", "stage": "round16", "group_name": None, "stadium": "MetLife Stadium"},
    {"home": "W53", "away": "W54", "date": "2026-07-11 18:00", "stage": "round16", "group_name": None, "stadium": "AT&T Stadium"},
    {"home": "W51", "away": "W52", "date": "2026-07-12 14:00", "stage": "round16", "group_name": None, "stadium": "SoFi Stadium"},
    {"home": "W55", "away": "W56", "date": "2026-07-12 18:00", "stage": "round16", "group_name": None, "stadium": "NRG Stadium"},
    {"home": "W57", "away": "W58", "date": "2026-07-13 14:00", "stage": "round16", "group_name": None, "stadium": "Lumen Field"},
    {"home": "W61", "away": "W62", "date": "2026-07-13 18:00", "stage": "round16", "group_name": None, "stadium": "Mercedes-Benz Stadium"},
    {"home": "W59", "away": "W60", "date": "2026-07-14 14:00", "stage": "round16", "group_name": None, "stadium": "Hard Rock Stadium"},
    {"home": "W63", "away": "W64", "date": "2026-07-14 18:00", "stage": "round16", "group_name": None, "stadium": "Levi's Stadium"},
    # Quarter-finals
    {"home": "W65", "away": "W66", "date": "2026-07-17 14:00", "stage": "quarter", "group_name": None, "stadium": "AT&T Stadium"},
    {"home": "W69", "away": "W70", "date": "2026-07-17 18:00", "stage": "quarter", "group_name": None, "stadium": "SoFi Stadium"},
    {"home": "W67", "away": "W68", "date": "2026-07-18 14:00", "stage": "quarter", "group_name": None, "stadium": "MetLife Stadium"},
    {"home": "W71", "away": "W72", "date": "2026-07-18 18:00", "stage": "quarter", "group_name": None, "stadium": "NRG Stadium"},
    # Semi-finals
    {"home": "W73", "away": "W74", "date": "2026-07-21 20:00", "stage": "semi", "group_name": None, "stadium": "AT&T Stadium"},
    {"home": "W75", "away": "W76", "date": "2026-07-22 20:00", "stage": "semi", "group_name": None, "stadium": "SoFi Stadium"},
    # Third place
    {"home": "L77", "away": "L78", "date": "2026-07-25 14:00", "stage": "third_place", "group_name": None, "stadium": "Hard Rock Stadium"},
    # Final
    {"home": "W77", "away": "W78", "date": "2026-07-26 14:00", "stage": "final", "group_name": None, "stadium": "MetLife Stadium"},
]


def seed_teams(session: Session) -> list[Team]:
    teams = []
    for t in TEAMS_DATA:
        team = Team(**t)
        session.add(team)
        teams.append(team)
    session.commit()
    return teams


def seed_stadiums(session: Session) -> list[Stadium]:
    stadiums = []
    for s in STADIUMS_DATA:
        stadium = Stadium(**s)
        session.add(stadium)
        stadiums.append(stadium)
    session.commit()
    return stadiums


def seed_matches(session: Session) -> list[Match]:
    teams = {t.name: t for t in session.query(Team).all()}
    stadiums = {s.name: s for s in session.query(Stadium).all()}
    matches = []
    for m in MATCHES_DATA:
        home_team = teams.get(m["home"])
        away_team = teams.get(m["away"])
        stadium = stadiums.get(m["stadium"])
        if home_team and away_team:
            match = Match(
                home_team_id=home_team.id,
                away_team_id=away_team.id,
                match_date=datetime.strptime(m["date"], "%Y-%m-%d %H:%M"),
                stage=m["stage"],
                group_name=m["group_name"],
                stadium_id=stadium.id if stadium else None,
                status="scheduled",
            )
            session.add(match)
            matches.append(match)
    session.commit()
    return matches


def seed_all(session: Session):
    seed_teams(session)
    seed_stadiums(session)
    seed_matches(session)
