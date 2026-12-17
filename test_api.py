import requests
import json

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 50.03017088445753, 
    "longitude": 19.94118255866943,
    "hourly": "temperature_2m",
    "timezone": "Europe/Warsaw",
    "forecast_days": 1
}

response = requests.get(url, params=params)
data = response.json()
print(type(response))
print(data)

with open("dane.json", "w") as plik:
    json.dump(data, plik, indent=1)