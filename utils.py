import json
import logging
from pathlib import Path
from datetime import datetime

WEATHER_CODES = {
    0: "☀️ Clear Sky",
    1: "🌤 Mainly Clear",
    2: "⛅ Partly Cloudy",
    3: "☁️ Overcast",
    45: "🌫 Fog",
    48: "🌫 Rime Fog",
    51: "🌦 Light Drizzle",
    53: "🌦 Moderate Drizzle",
    55: "🌧 Heavy Drizzle",
    61: "🌦 Slight Rain",
    63: "🌧 Moderate Rain",
    65: "⛈ Heavy Rain",
    71: "🌨 Slight Snow",
    73: "❄️ Moderate Snow",
    75: "❄️ Heavy Snow",
    80: "🌦 Rain Showers",
    81: "🌧 Heavy Rain Showers",
    82: "⛈ Violent Rain Showers",
    95: "⛈ Thunderstorm",
}


def setup_logger():
    Path("logs").mkdir(exist_ok=True)

    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def log_search(city, weather):
    logging.info(
        f"{city} | Temp={weather['temperature_2m']}°C | "
        f"Humidity={weather['relative_humidity_2m']}% | "
        f"Pressure={weather['pressure_msl']} hPa | "
        f"Wind={weather['wind_speed_10m']} km/h"
    )


def get_weather_description(code):
    return WEATHER_CODES.get(code, "❓ Unknown")


def save_history(city, weather):
    history_file = Path("data/history.json")

    history_file.parent.mkdir(exist_ok=True)

    if history_file.exists():
        with open(history_file, "r", encoding="utf-8") as file:
            try:
                history = json.load(file)
            except json.JSONDecodeError:
                history = []
    else:
        history = []

    history.append(
        {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "city": city,
            "temperature": weather["temperature_2m"],
            "humidity": weather["relative_humidity_2m"],
            "pressure": weather["pressure_msl"],
            "wind_speed": weather["wind_speed_10m"],
            "weather_code": weather["weather_code"],
        }
    )

    with open(history_file, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)