import json
import requests

with open("data/locations.json") as file:
    locations = json.load(file)

for location in locations:
    latitude = location["latitude"]
    longitude = location["longitude"]
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,precipitation,cloud_cover,wind_speed_10m,wind_gusts_10m",
        "hourly": "temperature_2m,precipitation_probability,rain,cloud_cover,wind_speed_10m,wind_gusts_10m",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,sunrise,sunset","timezone": "Atlantic/Canary",
    }
    response = requests.get("https://api.open-meteo.com/v1/forecast", params=params)
    print(response.status_code)
    print(f"{location['name']}: {response.json()['current']}")