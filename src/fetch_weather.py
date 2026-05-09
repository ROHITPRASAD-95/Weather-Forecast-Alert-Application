import requests
import pandas as pd

def fetch_weather():

    latitude = 28.6139
    longitude = 77.2090

    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}"
        f"&longitude={longitude}"
        f"&hourly=temperature_2m,"
        f"relative_humidity_2m,"
        f"precipitation"
        f"&forecast_days=2"
    )

    response = requests.get(url)
    data = response.json()

    weather_df = pd.DataFrame({
        "Time": data["hourly"]["time"][:24],
        "Temperature": data["hourly"]["temperature_2m"][:24],
        "Humidity": data["hourly"]["relative_humidity_2m"][:24],
        "Rain": data["hourly"]["precipitation"][:24]
    })

    return weather_df