"""
Weather Agent Example
Shows how to create a tool that returns structured data.
"""

from google.adk.agents import Agent


def get_weather(city: str) -> dict:
    """Get current weather information for a city.

    This tool provides weather data including temperature and conditions.
    Use this when users ask about weather, temperature, or conditions in a city.

    Args:
        city: The name of the city (e.g., "New York", "London", "Tokyo")

    Returns:
        Dictionary containing:
        - status: "success" or "error"
        - city: The city name (if successful)
        - temperature: Temperature in Fahrenheit (if successful)
        - condition: Weather condition like "sunny", "cloudy" (if successful)
        - message: Error message (if error)
    """
    # Mock weather data (in real app, call a weather API)
    weather_data = {
        "new york": {"temp": 72, "condition": "sunny"},
        "london": {"temp": 62, "condition": "cloudy"},
        "tokyo": {"temp": 75, "condition": "clear"},
        "paris": {"temp": 68, "condition": "rainy"},
        "sydney": {"temp": 80, "condition": "sunny"}
    }

    city_lower = city.lower()

    if city_lower in weather_data:
        data = weather_data[city_lower]
        return {
            "status": "success",
            "city": city,
            "temperature": data["temp"],
            "condition": data["condition"]
        }
    else:
        return {
            "status": "error",
            "message": f"Weather data not available for {city}. Try: New York, London, Tokyo, Paris, or Sydney."
        }


# Create weather agent
weather_agent = Agent(
    name="weather_assistant",
    model="gemini-2.0-flash",
    instruction="""You are a friendly weather assistant.

Help users get weather information for different cities.
When providing weather info, mention both temperature and conditions.
If weather data is not available, politely suggest available cities.""",
    tools=[get_weather]
)


# For running this file directly
root_agent = weather_agent
