"""Current weather lookup using the OpenWeatherMap API."""
import os
import requests

API_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city, api_key):
    try:
        response = requests.get(API_URL, params={
            "q": city, "appid": api_key, "units": "metric"
        }, timeout=15)
        if response.status_code == 404:
            print("City not found. Check the spelling."); return
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        print(f"Could not fetch weather: {exc}"); return
    weather = data["weather"][0]
    main = data["main"]
    wind = data.get("wind", {}).get("speed", "N/A")
    print(f"\nWeather in {data['name']}, {data['sys']['country']}")
    print(f"Condition: {weather['description'].title()}")
    print(f"Temperature: {main['temp']} °C (feels like {main['feels_like']} °C)")
    print(f"Humidity: {main['humidity']}%")
    print(f"Wind speed: {wind} m/s")

def main():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("Missing API key. Set the OPENWEATHER_API_KEY environment variable.")
        return
    city = input("Enter city name: ").strip()
    if city: get_weather(city, api_key)
    else: print("City cannot be empty.")

if __name__ == "__main__":
    main()
