"""
Combined Workflow Example
Demonstrates mixing Sequential and Parallel patterns.
"""

from google.adk.agents import Agent, SequentialAgent, ParallelAgent


# Mock tools
def research_web(topic: str) -> dict:
    """Research topic on web."""
    return {"source": "web", "findings": f"Web research about {topic}"}


def research_database(topic: str) -> dict:
    """Research topic in database."""
    return {"source": "database", "findings": f"Database info about {topic}"}


# Step 1: Parallel Research (gather from multiple sources simultaneously)
web_researcher = Agent(
    name="web_researcher",
    model="gemini-2.0-flash",
    instruction="Research the topic using web search. Store findings in state['web_research'].",
    tools=[research_web]
)

db_researcher = Agent(
    name="db_researcher",
    model="gemini-2.0-flash",
    instruction="Research the topic in the database. Store findings in state['db_research'].",
    tools=[research_database]
)

parallel_research = ParallelAgent(
    name="parallel_research",
    sub_agents=[web_researcher, db_researcher]
)

# Step 2: Synthesize results
synthesizer = Agent(
    name="synthesizer",
    model="gemini-2.0-flash",
    instruction="""Combine research from state['web_research'] and state['db_research'].
    Create a comprehensive summary and store in state['synthesis']."""
)

# Step 3: Create final output
formatter = Agent(
    name="formatter",
    model="gemini-2.0-flash",
    instruction="""Take the synthesis from state['synthesis'] and format it into
    a professional report with sections: Summary, Key Findings, Conclusion."""
)

# Complete workflow: Parallel research → Synthesize → Format
root_agent = SequentialAgent(
    name="research_workflow",
    sub_agents=[
        parallel_research,  # Step 1: Research in parallel
        synthesizer,        # Step 2: Combine findings
        formatter          # Step 3: Format output
    ]
)


if __name__ == "__main__":
    print("=== Combined Workflow Demo ===\n")
    print("Pipeline: [Parallel Research] → Synthesize → Format\n")

    topic = "Machine Learning trends 2024"
    print(f"Topic: {topic}\n")

    result = root_agent.run(f"Research and create report about: {topic}")
    print(f"\nFinal Report:\n{result}\n")
