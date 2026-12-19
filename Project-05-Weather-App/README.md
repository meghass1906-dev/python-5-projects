# Project 05 — Weather App with OpenWeather API

Install dependencies with `pip install -r requirements.txt`. Create an API key at https://openweathermap.org/api, then set it as an environment variable.

Windows PowerShell:
```powershell
$env:OPENWEATHER_API_KEY="your_api_key"
python main.py
```
macOS/Linux:
```bash
export OPENWEATHER_API_KEY="your_api_key"
python main.py
```

The app displays current conditions, temperature, feels-like temperature, humidity, and wind speed. It does not claim to provide a multi-day forecast.
