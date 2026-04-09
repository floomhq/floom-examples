from floom import app, context


@app.action
def get_weather(city: str = "Berlin") -> dict:
    """Fetch current weather for a city using WeatherAPI."""
    import requests

    api_key = context.get_secret("WEATHER_API_KEY")
    resp = requests.get(
        f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
    )
    data = resp.json()
    current = data["current"]
    return {
        "city": data["location"]["name"],
        "country": data["location"]["country"],
        "temp_c": current["temp_c"],
        "temp_f": current["temp_f"],
        "condition": current["condition"]["text"],
        "humidity": current["humidity"],
        "wind_kph": current["wind_kph"],
    }
