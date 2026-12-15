from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.request import urlopen
from pathlib import Path
import json
from build import scene

url = 'https://api.open-meteo.com/v1/forecast?latitude=43.6045&longitude=1.444&current=weather_code,is_day'
with urlopen(url, timeout=20) as response:
    current = json.load(response)['current']
code = current['weather_code']
weather = 'snow' if code in (71,73,75,77,85,86) else 'rain' if code >= 51 else 'cloudy' if code >= 3 else 'clear'
month = datetime.now(ZoneInfo('Europe/Paris')).month
season = 1 if month in (3,4,5) else 2 if month in (9,10,11) else 0
Path('desk.svg').write_text(scene('day' if current['is_day'] else 'night', weather, season))
