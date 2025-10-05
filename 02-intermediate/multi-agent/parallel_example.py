"""
Fan-Out/Gather Pattern Example
Demonstrates Parallel execution followed by synthesis.
"""

from google.adk.agents import LlmAgent, ParallelAgent, SequentialAgent


# Mock tools for data gathering
def get_market_data() -> dict:
    """Get current market data."""
    return {
        "stocks": {
            "AAPL": {"price": 178.25, "change": "+2.1%"},
            "GOOGL": {"price": 142.50, "change": "+1.5%"},
            "MSFT": {"price": 380.00, "change": "-0.3%"}
        },
        "indices": {
            "S&P 500": "+0.8%",
            "NASDAQ": "+1.2%",
            "DOW": "+0.5%"
        }
    }


def get_weather_data() -> dict:
    """Get current weather information."""
    return {
        "current": {
            "temperature": "72°F",
            "condition": "Partly cloudy",
            "humidity": "65%"
        },
        "forecast": {
            "tomorrow": "Sunny, High 78°F",
            "this_week": "Mostly sunny, temps 70-80°F"
        }
    }


def get_news_headlines() -> dict:
    """Get current news headlines."""
    return {
        "headlines": [
            "Tech companies announce AI partnerships",
            "New climate agreement reached at summit",
            "Markets reach new highs on positive earnings",
            "Breakthrough in renewable energy storage"
        ],
        "categories": {
            "tech": "AI developments continue",
            "business": "Strong economic indicators",
            "science": "Clean energy advances"
        }
    }


def get_calendar_events() -> dict:
    """Get today's calendar events."""
    return {
        "events": [
            {
                "time": "9:00 AM",
                "title": "Team Standup",
                "duration": "30 min"
            },
            {
                "time": "11:00 AM",
                "title": "Client Presentation",
                "duration": "1 hour"
            },
            {
                "time": "2:00 PM",
                "title": "Project Planning",
                "duration": "1 hour"
            },
            {
                "time": "4:00 PM",
                "title": "Code Review",
                "duration": "45 min"
            }
        ],
        "total_meetings": 4
    }


# Parallel agents - each gathers different data

market_agent = LlmAgent(
    model='gemini-2.0-flash',
    name="MarketAnalyst",
    description="Provides market and stock information",
    instruction="""You are a market analyst.

    Use get_market_data to fetch current market information.
    Present stock prices and index changes clearly.
    Highlight significant movements.""",
    tools=[get_market_data],
    output_key="market_info"
)

weather_agent = LlmAgent(
    model='gemini-2.0-flash',
    name="WeatherReporter",
    description="Provides weather forecasts",
    instruction="""You are a weather reporter.

    Use get_weather_data to fetch weather information.
    Provide current conditions and forecast.
    Be concise but informative.""",
    tools=[get_weather_data],
    output_key="weather_info"
)

news_agent = LlmAgent(
    model='gemini-2.0-flash',
    name="NewsReporter",
    description="Provides news headlines and summaries",
    instruction="""You are a news reporter.

    Use get_news_headlines to fetch current headlines.
    Summarize the top stories clearly.
    Group by category if relevant.""",
    tools=[get_news_headlines],
    output_key="news_info"
)

calendar_agent = LlmAgent(
    model='gemini-2.0-flash',
    name="CalendarAssistant",
    description="Provides calendar and schedule information",
    instruction="""You are a calendar assistant.

    Use get_calendar_events to fetch today's schedule.
    Present events in chronological order.
    Highlight time conflicts if any.""",
    tools=[get_calendar_events],
    output_key="calendar_info"
)

# Parallel execution - all run simultaneously
data_gatherers = ParallelAgent(
    name="DataGatherers",
    description="Gather information from multiple sources in parallel",
    sub_agents=[market_agent, weather_agent, news_agent, calendar_agent]
)

# Synthesizer - combines all the gathered data
synthesizer = LlmAgent(
    model='gemini-2.5-flash',  # More capable model for synthesis
    name="BriefingSynthesizer",
    instruction="""You are a briefing synthesizer.

    You have access to information from multiple sources:
    - Market data: {market_info}
    - Weather: {weather_info}
    - News: {news_info}
    - Calendar: {calendar_info}

    Your task:
    1. Combine all information into a cohesive morning briefing
    2. Structure it with clear sections:
       - 📅 Calendar Highlights
       - 🌤️  Weather Update
       - 📰 News Summary
       - 📈 Market Overview
    3. Keep it concise but comprehensive
    4. Make it easy to scan

    Present a professional, well-formatted briefing."""
)

# Complete workflow: Gather in parallel → Synthesize
morning_briefing = SequentialAgent(
    name="MorningBriefing",
    sub_agents=[
        data_gatherers,  # Run all data collection in parallel
        synthesizer     # Then combine into briefing
    ]
)

# Export for ADK
root_agent = morning_briefing


if __name__ == "__main__":
    print("=== Morning Briefing System ===\n")
    print("Fan-Out/Gather Pattern:")
    print("1. Parallel data collection (4 agents run simultaneously)")
    print("2. Sequential synthesis (combine into single briefing)\n")

    print("Agents running in parallel:")
    print("  - Market Analyst (stocks & indices)")
    print("  - Weather Reporter (forecast)")
    print("  - News Reporter (headlines)")
    print("  - Calendar Assistant (schedule)\n")

    print("Try running with: adk web")
    print("Then type: 'Give me my morning briefing'")
    print("\nYou'll see:")
    print("1. All 4 data agents execute concurrently (fast!)")
    print("2. Synthesizer combines into a cohesive briefing")
