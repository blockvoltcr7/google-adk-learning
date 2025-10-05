"""
Sequential Workflow Example
Demonstrates step-by-step execution where each agent builds on the previous.
"""

from google.adk.agents import Agent, SequentialAgent


# Agent 1: Researcher
researcher = Agent(
    name="researcher",
    model="gemini-2.0-flash",
    instruction="""You are a research assistant.

    When given a topic, provide 3-4 key facts about it.
    Store your findings in state["research_results"].
    Be concise but informative."""
)

# Agent 2: Writer
writer = Agent(
    name="writer",
    model="gemini-2.0-flash",
    instruction="""You are a content writer.

    Use the research results from state["research_results"] to write
    a short article (2-3 paragraphs).
    Store your article in state["article"]."""
)

# Agent 3: Editor
editor = Agent(
    name="editor",
    model="gemini-2.0-flash",
    instruction="""You are an editor.

    Review the article from state["article"] and provide:
    1. A quality score (1-10)
    2. 2-3 suggestions for improvement

    Store your feedback in state["editor_feedback"]."""
)

# Create sequential workflow
content_pipeline = SequentialAgent(
    name="content_pipeline",
    sub_agents=[researcher, writer, editor]
)

# For ADK to discover
root_agent = content_pipeline


if __name__ == "__main__":
    print("=== Sequential Workflow Demo ===\n")
    print("Pipeline: Research → Write → Edit\n")

    topic = "Artificial Intelligence in Healthcare"
    print(f"Topic: {topic}\n")

    result = content_pipeline.run(f"Create content about: {topic}")
    print(f"\nFinal Result:\n{result}\n")
