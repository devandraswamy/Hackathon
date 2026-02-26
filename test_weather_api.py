"""
Test script for weather API endpoints.
Tests the new Open-Meteo weather integration.
"""
from modules.weather_service import (
    get_weather_summary,
    get_weather_forecast,
    get_agricultural_weather
)


def test_current_weather():
    """Test current weather retrieval."""
    print("=" * 60)
    print("Testing Current Weather")
    print("=" * 60)
    
    # Salem, India coordinates
    latitude = 11.6643
    longitude = 78.1460
    
    weather = get_weather_summary(latitude, longitude)
    
    if "error" in weather:
        print(f"❌ Error: {weather['error']}")
        return False
    
    print(f"✅ Temperature: {weather.get('temperature')}°C")
    print(f"✅ Apparent Temperature: {weather.get('apparent_temperature')}°C")
    print(f"✅ Humidity: {weather.get('humidity')}%")
    print(f"✅ Wind Speed: {weather.get('wind_speed')} km/h")
    print(f"✅ Precipitation: {weather.get('precipitation')} mm")
    print(f"✅ Conditions: {weather.get('conditions')}")
    print(f"✅ Is Day: {weather.get('is_day')}")
    print(f"✅ Source: {weather.get('source')}")
    
    return True


def test_weather_forecast():
    """Test weather forecast retrieval."""
    print("\n" + "=" * 60)
    print("Testing Weather Forecast (7 days)")
    print("=" * 60)
    
    latitude = 11.6643
    longitude = 78.1460
    
    forecast = get_weather_forecast(latitude, longitude, days=7)
    
    if "error" in forecast:
        print(f"❌ Error: {forecast['error']}")
        return False
    
    print(f"✅ Forecast Days: {len(forecast.get('forecast', []))}")
    print(f"✅ Source: {forecast.get('source')}")
    
    # Show first 3 days
    for i, day in enumerate(forecast.get('forecast', [])[:3], 1):
        print(f"\nDay {i} ({day['date']}):")
        print(f"  Temperature: {day['temp_min']}°C - {day['temp_max']}°C")
        print(f"  Conditions: {day['conditions']}")
        print(f"  Precipitation: {day['precipitation']}mm ({day['precipitation_probability']}%)")
        print(f"  Wind Speed: {day['wind_speed_max']} km/h")
    
    return True


def test_agricultural_weather():
    """Test agricultural weather retrieval."""
    print("\n" + "=" * 60)
    print("Testing Agricultural Weather")
    print("=" * 60)
    
    latitude = 11.6643
    longitude = 78.1460
    
    agri_weather = get_agricultural_weather(latitude, longitude)
    
    if "error" in agri_weather:
        print(f"❌ Error: {agri_weather['error']}")
        return False
    
    print(f"✅ Temperature: {agri_weather.get('temperature')}°C")
    print(f"✅ Humidity: {agri_weather.get('humidity')}%")
    print(f"✅ Wind Speed: {agri_weather.get('wind_speed')} km/h")
    print(f"✅ Precipitation: {agri_weather.get('precipitation')} mm")
    print(f"✅ Evapotranspiration: {agri_weather.get('evapotranspiration')} mm")
    print(f"✅ Sunshine Duration: {agri_weather.get('sunshine_duration')} seconds")
    print(f"✅ Source: {agri_weather.get('source')}")
    
    if agri_weather.get('note'):
        print(f"ℹ️  Note: {agri_weather.get('note')}")
    
    return True


def main():
    """Run all weather tests."""
    print("\n🌤️  Open-Meteo Weather API Integration Tests\n")
    
    results = []
    
    # Test 1: Current Weather
    results.append(("Current Weather", test_current_weather()))
    
    # Test 2: Weather Forecast
    results.append(("Weather Forecast", test_weather_forecast()))
    
    # Test 3: Agricultural Weather
    results.append(("Agricultural Weather", test_agricultural_weather()))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All weather API tests passed!")
        print("\n📝 Key Features:")
        print("  ✅ No API key required")
        print("  ✅ Unlimited requests")
        print("  ✅ Global coverage")
        print("  ✅ Agricultural data support")
        print("  ✅ 7-16 day forecasts")
        print("\n📖 See WEATHER_API_GUIDE.md for complete documentation")
    else:
        print("\n⚠️  Some tests failed. Check your internet connection.")


if __name__ == "__main__":
    main()
