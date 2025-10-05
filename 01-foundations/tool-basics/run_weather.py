"""
Run the weather agent with example queries.
"""

from weather_agent import weather_agent


def main():
    print("=== Weather Agent Demo ===\n")

    queries = [
        "What's the weather in London?",
        "How's the weather in Tokyo?",
        "Tell me about the weather in New York",
        "What's the weather like in Berlin?",  # Not available
    ]

    for query in queries:
        print(f"User: {query}")
        response = weather_agent.run(query)
        print(f"Agent: {response}\n")
        print("-" * 60 + "\n")


if __name__ == "__main__":
    main()
