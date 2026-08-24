import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.openweathermap.org/data/2.5"
API_KEY = os.getenv("OPENWEATHER_API_KEY")

class WeatherAPI:
    @staticmethod
    def get_current_weather(city: str) -> dict:
        """Fetch current weather for a city"""
        try:
            url = f"{BASE_URL}/weather"
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            return {
                "success": True,
                "city": data.get("name"),
                "country": data.get("sys", {}).get("country"),
                "temperature": data.get("main", {}).get("temp"),
                "feels_like": data.get("main", {}).get("feels_like"),
                "humidity": data.get("main", {}).get("humidity"),
                "pressure": data.get("main", {}).get("pressure"),
                "description": data.get("weather", [{}])[0].get("description"),
                "icon": data.get("weather", [{}])[0].get("icon"),
                "wind_speed": data.get("wind", {}).get("speed"),
                "wind_deg": data.get("wind", {}).get("deg"),
                "clouds": data.get("clouds", {}).get("all"),
                "visibility": data.get("visibility"),
                "sunrise": datetime.fromtimestamp(data.get("sys", {}).get("sunrise")).strftime("%H:%M:%S"),
                "sunset": datetime.fromtimestamp(data.get("sys", {}).get("sunset")).strftime("%H:%M:%S"),
            }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"API Error: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error: {str(e)}"
            }

    @staticmethod
    def get_forecast(city: str) -> dict:
        """Fetch 5-day forecast for a city"""
        try:
            url = f"{BASE_URL}/forecast"
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            forecasts = []
            for item in data.get("list", []):
                forecasts.append({
                    "datetime": item.get("dt_txt"),
                    "temperature": item.get("main", {}).get("temp"),
                    "feels_like": item.get("main", {}).get("feels_like"),
                    "humidity": item.get("main", {}).get("humidity"),
                    "description": item.get("weather", [{}])[0].get("description"),
                    "icon": item.get("weather", [{}])[0].get("icon"),
                    "wind_speed": item.get("wind", {}).get("speed"),
                    "rain_probability": item.get("pop", 0) * 100,
                    "clouds": item.get("clouds", {}).get("all"),
                })
            
            return {
                "success": True,
                "city": data.get("city", {}).get("name"),
                "country": data.get("city", {}).get("country"),
                "forecast": forecasts
            }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"API Error: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error: {str(e)}"
            }

    @staticmethod
    def get_weather_by_coordinates(lat: float, lon: float) -> dict:
        """Fetch weather using latitude and longitude"""
        try:
            url = f"{BASE_URL}/weather"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": API_KEY,
                "units": "metric"
            }
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            return {
                "success": True,
                "city": data.get("name"),
                "country": data.get("sys", {}).get("country"),
                "temperature": data.get("main", {}).get("temp"),
                "feels_like": data.get("main", {}).get("feels_like"),
                "humidity": data.get("main", {}).get("humidity"),
                "pressure": data.get("main", {}).get("pressure"),
                "description": data.get("weather", [{}])[0].get("description"),
                "icon": data.get("weather", [{}])[0].get("icon"),
                "wind_speed": data.get("wind", {}).get("speed"),
                "wind_deg": data.get("wind", {}).get("deg"),
                "clouds": data.get("clouds", {}).get("all"),
                "visibility": data.get("visibility"),
            }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"API Error: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error: {str(e)}"
            }
