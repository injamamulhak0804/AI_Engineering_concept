import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

GEO_CODE_URL = os.getenv("GEO_CODE_URL", "https://geocoding-api.open-meteo.com/v1/search")

FORECAST_URL = os.getenv("FORECAST_URL", "https://api.open-meteo.com/v1/forecast")

WEATHER_REQUEST_TIMEOUT = os.getenv("WEATHER_REQUEST_TIMEOUT", 10)

PROJECT_ROOT = Path(__file__).parent.parent

PROMPTS_DIR = PROJECT_ROOT / "weather_agent" / "prompts"

MAX_TURNS = int(os.getenv("MAX_TURNS", 5))