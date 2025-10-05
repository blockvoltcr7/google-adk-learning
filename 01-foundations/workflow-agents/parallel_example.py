"""
Parallel Workflow Example
Demonstrates concurrent execution of independent tasks.
"""

from google.adk.agents import Agent, ParallelAgent


# Define mock tools
def get_weather(city: str = "New York") -> dict:
    """Get weather information."""
    return {
        "city": city,
        "temperature": 72,
        "condition": "sunny"
    }


def get_news() -> dict:
    """Get top news headlines."""
    return {
        "headlines": [
            "Tech stocks reach new high",
            "Scientists discover new planet",
            "Local team wins championship"
        ]
    }


def get_calendar() -> dict:
    """Get today's calendar events."""
    return {
        "events": [
            "9:00 AM - Team standup",
            "2:00 PM - Client meeting",
            "4:00 PM - Project review"
        ]
    }


# Create specialized agents
weather_agent = Agent(
    name="weather_agent",
    model="gemini-2.0-flash",
    instruction="Provide weather information in a friendly way.",
    tools=[get_weather]
)

news_agent = Agent(
    name="news_agent",
    model="gemini-2.0-flash",
    instruction="Summarize news headlines concisely.",
    tools=[get_news]
)

calendar_agent = Agent(
    name="calendar_agent",
    model="gemini-2.0-flash",
    instruction="Present calendar events clearly.",
    tools=[get_calendar]
)

# Create parallel workflow - all run at same time!
morning_briefing = ParallelAgent(
    name="morning_briefing",
    sub_agents=[weather_agent, news_agent, calendar_agent]
)

root_agent = morning_briefing


if __name__ == "__main__":
    print("=== Parallel Workflow Demo ===\n")
    print("Running weather, news, and calendar agents simultaneously...\n")

    result = morning_briefing.run("Give me my morning briefing")
    print(f"\nResults:\n{result}\n")
