"""
Weather data service abstraction.
Uses Open-Meteo API - Free, open-source, no API key required.
"""
from typing import Dict, Any, Optional, List
import requests
from datetime import datetime, timedelta
from config import Config


def get_weather_summary(latitude: float, longitude: float) -> Dict[str, Any]:
    """
    Get current weather summary using Open-Meteo API (free, open-source).
    
    Open-Meteo Features:
    - No API key required
    - No rate limits
    - Open-source
    - High accuracy
    - Global coverage
    
    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
    
    Returns:
        Structured weather data dictionary with:
        - temperature: Current temperature in Celsius
        - humidity: Relative humidity percentage
        - wind_speed: Wind speed in km/h
        - precipitation: Precipitation in mm
        - weather_code: WMO weather code
        - conditions: Human-readable weather description
        - latitude: Requested latitude
        - longitude: Requested longitude
        - error: Error message if request failed
    """
    # Validate coordinates
    if not isinstance(latitude, (int, float)) or not isinstance(longitude, (int, float)):
        return {
            "error": "Invalid coordinates: latitude and longitude must be numeric",
            "latitude": latitude,
            "longitude": longitude
        }
    
    if not (-90 <= latitude <= 90):
        return {
            "error": f"Invalid latitude: {latitude}. Must be between -90 and 90",
            "latitude": latitude,
            "longitude": longitude
        }
    
    if not (-180 <= longitude <= 180):
        return {
            "error": f"Invalid longitude: {longitude}. Must be between -180 and 180",
            "latitude": latitude,
            "longitude": longitude
        }
    
    try:
        # Open-Meteo API (free, no API key required)
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,precipitation,weather_code,wind_speed_10m,apparent_temperature,is_day",
            "timezone": "auto"
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current", {})
        weather_code = current.get("weather_code", 0)
        
        return {
            "temperature": current.get("temperature_2m"),
            "apparent_temperature": current.get("apparent_temperature"),
            "humidity": current.get("relative_humidity_2m"),
            "wind_speed": current.get("wind_speed_10m"),
            "precipitation": current.get("precipitation", 0),
            "weather_code": weather_code,
            "conditions": _decode_weather_code(weather_code),
            "is_day": current.get("is_day", 1) == 1,
            "latitude": latitude,
            "longitude": longitude,
            "source": "open-meteo",
            "timestamp": current.get("time")
        }
        
    except requests.exceptions.Timeout:
        return {
            "error": "Request timeout: Weather service took too long to respond",
            "latitude": latitude,
            "longitude": longitude
        }
    except requests.exceptions.ConnectionError:
        return {
            "error": "Connection error: Unable to reach weather service",
            "latitude": latitude,
            "longitude": longitude
        }
    except requests.exceptions.HTTPError as e:
        return {
            "error": f"HTTP error: {e.response.status_code}",
            "latitude": latitude,
            "longitude": longitude
        }
    except Exception as e:
        return {
            "error": f"Unexpected error: {str(e)}",
            "latitude": latitude,
            "longitude": longitude
        }


def get_weather_forecast(
    latitude: float,
    longitude: float,
    days: int = 7
) -> Dict[str, Any]:
    """
    Get weather forecast using Open-Meteo API.
    
    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
        days: Number of days to forecast (1-16)
    
    Returns:
        Dictionary with daily forecast data
    """
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,weather_code,wind_speed_10m_max",
            "timezone": "auto",
            "forecast_days": min(days, 16)
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        daily = data.get("daily", {})
        
        forecast = []
        for i in range(len(daily.get("time", []))):
            forecast.append({
                "date": daily["time"][i],
                "temp_max": daily["temperature_2m_max"][i],
                "temp_min": daily["temperature_2m_min"][i],
                "precipitation": daily["precipitation_sum"][i],
                "precipitation_probability": daily["precipitation_probability_max"][i],
                "weather_code": daily["weather_code"][i],
                "conditions": _decode_weather_code(daily["weather_code"][i]),
                "wind_speed_max": daily["wind_speed_10m_max"][i]
            })
        
        return {
            "latitude": latitude,
            "longitude": longitude,
            "forecast": forecast,
            "source": "open-meteo"
        }
        
    except Exception as e:
        return {
            "error": f"Forecast retrieval failed: {str(e)}",
            "latitude": latitude,
            "longitude": longitude
        }


def get_agricultural_weather(
    latitude: float,
    longitude: float
) -> Dict[str, Any]:
    """
    Get agricultural-specific weather data using Open-Meteo.
    
    Includes:
    - Current weather conditions
    - Evapotranspiration (ET0) - important for irrigation planning
    - Sunshine duration
    
    Note: Advanced soil parameters require paid tier.
    
    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
    
    Returns:
        Agricultural weather data
    """
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
            "daily": "et0_fao_evapotranspiration,sunshine_duration",
            "timezone": "auto",
            "forecast_days": 1
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current", {})
        daily = data.get("daily", {})
        
        return {
            "temperature": current.get("temperature_2m"),
            "humidity": current.get("relative_humidity_2m"),
            "wind_speed": current.get("wind_speed_10m"),
            "precipitation": current.get("precipitation", 0),
            "evapotranspiration": daily.get("et0_fao_evapotranspiration", [None])[0],
            "sunshine_duration": daily.get("sunshine_duration", [None])[0],
            "latitude": latitude,
            "longitude": longitude,
            "source": "open-meteo",
            "note": "Advanced soil parameters require paid tier"
        }
        
    except Exception as e:
        return {
            "error": f"Agricultural weather retrieval failed: {str(e)}",
            "latitude": latitude,
            "longitude": longitude
        }


def _decode_weather_code(code: int) -> str:
    """
    Decode WMO weather code to human-readable description.
    
    Args:
        code: WMO weather code
    
    Returns:
        Weather description string
    """
    weather_codes = {
        0: "clear sky",
        1: "mainly clear",
        2: "partly cloudy",
        3: "overcast",
        45: "foggy",
        48: "depositing rime fog",
        51: "light drizzle",
        53: "moderate drizzle",
        55: "dense drizzle",
        61: "slight rain",
        63: "moderate rain",
        65: "heavy rain",
        71: "slight snow",
        73: "moderate snow",
        75: "heavy snow",
        77: "snow grains",
        80: "slight rain showers",
        81: "moderate rain showers",
        82: "violent rain showers",
        85: "slight snow showers",
        86: "heavy snow showers",
        95: "thunderstorm",
        96: "thunderstorm with slight hail",
        99: "thunderstorm with heavy hail"
    }
    
    return weather_codes.get(code, "unknown")


# Legacy function for backward compatibility
def fetch_weather_data(location: str) -> Dict[str, Any]:
    """
    Legacy function - returns mock data.
    Use get_weather_summary() with coordinates instead.
    
    Args:
        location: Location name
    
    Returns:
        Mock weather data
    """
    return _mock_weather_data(location)


def _mock_weather_data(location: str) -> Dict[str, Any]:
    """
    Return mock weather data for testing.
    
    Args:
        location: Location name
    
    Returns:
        Mock weather data
    """
    return {
        "temperature": 28.5,
        "humidity": 65,
        "conditions": "partly cloudy",
        "wind_speed": 12.5,
        "location": location,
        "mock": True,
        "source": "mock"
    }
