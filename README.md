[weather-cli-README.md](https://github.com/user-attachments/files/26546810/weather-cli-README.md)
# 🌤️ weather-cli

A clean terminal weather tool written in Python. Get current conditions and a 5-day forecast for any city worldwide — no API key required.

```
────────────────────────────────────────
  📍 Istanbul, Turkey
────────────────────────────────────────
  🌡️  18°C   —  Partly cloudy
  💨  Wind: 14 km/h   💧 Humidity: 62%
────────────────────────────────────────
  5-Day Forecast:
────────────────────────────────────────
  Tue 08 Apr    12°–21°   0.0mm  Clear sky
  Wed 09 Apr    13°–23°   0.0mm  Mainly clear
  Thu 10 Apr    11°–19°   3.2mm  Light rain
  Fri 11 Apr    10°–17°   1.0mm  Partly cloudy
  Sat 12 Apr    12°–20°   0.0mm  Clear sky
────────────────────────────────────────
```

## Features

- Current temperature, wind speed, humidity and weather condition
- 5-day forecast with daily min/max and precipitation
- Automatic city geocoding — just type any city name
- Zero dependencies — uses Python standard library only
- Powered by the free [Open-Meteo API](https://open-meteo.com/)

## Usage

```bash
# Default: Istanbul
python weather.py

# Any city
python weather.py London
python weather.py New York
python weather.py Tokyo
```

## Requirements

- Python 3.7+
- No pip installs needed

## How it works

1. Geocodes the city name using the Open-Meteo Geocoding API
2. Fetches current + 5-day forecast from the Open-Meteo Forecast API
3. Maps WMO weather codes to human-readable descriptions
4. Renders a clean formatted output in the terminal

## Author

[Salih İbrahim Uslucan](https://linkedin.com/in/salihibrahimuslucan) — Android & Python developer, Istanbul
