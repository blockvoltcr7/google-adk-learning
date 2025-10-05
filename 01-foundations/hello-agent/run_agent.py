"""
Optional: Run the agent programmatically
This shows how to use the agent in a Python script.
"""

from agent import root_agent

def main():
    print("=== Hello Agent Demo ===\n")

    # Test queries
    queries = [
        "Hello!",
        "What can you help me with?",
        "Tell me a fun fact about Python"
    ]

    for query in queries:
        print(f"User: {query}")
        response = root_agent.run(query)
        print(f"Agent: {response}\n")
        print("-" * 50 + "\n")

if __name__ == "__main__":
    main()
