"""
Run the calculator agent with example queries.
"""

from agent import root_agent


def main():
    print("=== Calculator Agent Demo ===\n")

    queries = [
        "What is 15 + 27?",
        "Multiply 8 by 7",
        "Divide 100 by 4",
        "What's 50 divided by 0?",  # Test error handling
    ]

    for query in queries:
        print(f"User: {query}")
        response = root_agent.run(query)
        print(f"Agent: {response}\n")
        print("-" * 60 + "\n")


if __name__ == "__main__":
    main()
