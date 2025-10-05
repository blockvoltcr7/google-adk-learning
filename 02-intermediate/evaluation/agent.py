"""
Exercise 6: Evaluation & Testing - Weather Agent
A simple agent designed to demonstrate testing and evaluation.
"""

from google.adk.agents import LlmAgent


def get_weather(location: str) -> dict:
    """Get current weather for a location.

    Args:
        location: City name

    Returns:
        Weather information
    """
    # Mock weather data
    weather_db = {
        "London": {"temp": "15°C", "condition": "Cloudy"},
        "Paris": {"temp": "18°C", "condition": "Sunny"},
        "New York": {"temp": "22°C", "condition": "Partly cloudy"},
        "Tokyo": {"temp": "20°C", "condition": "Rainy"}
    }

    if location in weather_db:
        return {
            "status": "success",
            "location": location,
            **weather_db[location]
        }
    else:
        return {
            "status": "error",
            "message": f"Weather data not available for {location}"
        }


def get_forecast(location: str, days: int = 3) -> dict:
    """Get weather forecast for a location.

    Args:
        location: City name
        days: Number of days (1-7)

    Returns:
        Forecast information
    """
    if days < 1 or days > 7:
        return {
            "status": "error",
            "message": "Forecast available for 1-7 days only"
        }

    return {
        "status": "success",
        "location": location,
        "days": days,
        "forecast": f"{days}-day forecast for {location}: Mostly sunny"
    }


root_agent = LlmAgent(
    model='gemini-2.0-flash',
    name="WeatherAgent",
    instruction="""You are a weather assistant.

    You can:
    - Provide current weather with get_weather tool
    - Provide forecasts with get_forecast tool

    Be helpful and concise.""",
    tools=[get_weather, get_forecast]
)
