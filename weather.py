import sys
import urllib.request
import urllib.parse
import json
from datetime import datetime

BASE_URL = "https://api.open-meteo.com/v1/forecast"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"

WMO_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Foggy", 48: "Icy fog", 51: "Light drizzle", 53: "Drizzle",
    55: "Heavy drizzle", 61: "Light rain", 63: "Rain", 65: "Heavy rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow", 80: "Rain showers",
    81: "Heavy showers", 82: "Violent showers", 95: "Thunderstorm",
    96: "Thunderstorm w/ hail", 99: "Thunderstorm w/ heavy hail",
}

def fetch_json(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        return json.loads(response.read().decode())

def geocode(city):
    params = urllib.parse.urlencode({"name": city, "count": 1, "language": "en", "format": "json"})
    data = fetch_json(f"{GEO_URL}?{params}")
    results = data.get("results")
    if not results:
        print(f"City '{city}' not found.")
        sys.exit(1)
    r = results[0]
    return r["latitude"], r["longitude"], r["name"], r.get("country", "")

def get_weather(lat, lon):
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,weathercode,windspeed_10m,relative_humidity_2m",
        "daily": "temperature_2m_max,temperature_2m_min,weathercode,precipitation_sum",
        "timezone": "auto",
        "forecast_days": 5,
    })
    return fetch_json(f"{BASE_URL}?{params}")

def display(city, country, data):
    cur = data["current"]
    daily = data["daily"]

    temp = cur["temperature_2m"]
    code = cur["weathercode"]
    wind = cur["windspeed_10m"]
    humidity = cur["relative_humidity_2m"]
    condition = WMO_CODES.get(code, "Unknown")

    print(f"\n{'─'*40}")
    print(f"  📍 {city}, {country}")
    print(f"{'─'*40}")
    print(f"  🌡️  {temp}°C   —  {condition}")
    print(f"  💨  Wind: {wind} km/h   💧 Humidity: {humidity}%")
    print(f"{'─'*40}")
    print("  5-Day Forecast:")
    print(f"{'─'*40}")

    for i in range(5):
        date_str = daily["time"][i]
        date = datetime.strptime(date_str, "%Y-%m-%d").strftime("%a %d %b")
        t_max = daily["temperature_2m_max"][i]
        t_min = daily["temperature_2m_min"][i]
        precip = daily["precipitation_sum"][i]
        wcode = daily["weathercode"][i]
        desc = WMO_CODES.get(wcode, "Unknown")
        print(f"  {date:<12} {t_min:>4.0f}°–{t_max:<5.0f}°  {precip:>4.1f}mm  {desc}")

    print(f"{'─'*40}\n")

def main():
    city = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Istanbul"
    lat, lon, name, country = geocode(city)
    data = get_weather(lat, lon)
    display(name, country, data)

if __name__ == "__main__":
    main()
