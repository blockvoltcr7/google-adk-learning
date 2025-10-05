"""
Pipeline Pattern Example
Demonstrates Sequential workflow with state sharing via output_key.
"""

from google.adk.agents import LlmAgent, SequentialAgent


# Mock research tool
def research_topic(topic: str) -> dict:
    """Research a topic and return key findings.

    Args:
        topic: The topic to research

    Returns:
        Research findings
    """
    # Mock data - in production, this would call real APIs
    findings = {
        "AI in Healthcare": {
            "key_points": [
                "AI improves diagnostic accuracy by 20-30%",
                "Reduces administrative workload for doctors",
                "Enables personalized treatment plans",
                "Challenges include data privacy and bias"
            ],
            "sources": ["Journal of Medical AI", "Healthcare Tech Review"]
        },
        "Climate Change": {
            "key_points": [
                "Global temperatures rising 1.5°C since pre-industrial",
                "Renewable energy adoption increasing rapidly",
                "Extreme weather events more frequent",
                "Carbon capture technology shows promise"
            ],
            "sources": ["Climate Science Journal", "Environmental Reports"]
        }
    }

    # Return findings or generic response
    return findings.get(topic, {
        "key_points": [
            f"Research on {topic} shows significant developments",
            "Multiple perspectives exist on this topic",
            "Further study recommended"
        ],
        "sources": ["General Research Database"]
    })


# Step 1: Researcher - Gathers information
researcher = LlmAgent(
    model='gemini-2.0-flash',
    name="Researcher",
    instruction="""You are a research specialist.

    Your task:
    1. Use the research_topic tool to gather information
    2. Analyze the key findings
    3. Present the research in a clear, structured way

    Focus on accuracy and relevance.""",
    tools=[research_topic],
    output_key="research_findings"  # Saves to state automatically
)

# Step 2: Writer - Creates content from research
writer = LlmAgent(
    model='gemini-2.0-flash',
    name="Writer",
    instruction="""You are a content writer.

    Your task:
    1. Review the research from {research_findings}
    2. Write a compelling 2-3 paragraph article
    3. Include an engaging introduction and conclusion
    4. Make it accessible to general readers

    Write in a professional but engaging style.""",
    output_key="article_draft"  # Saves to state automatically
)

# Step 3: Editor - Reviews and improves content
editor = LlmAgent(
    model='gemini-2.5-flash',  # More capable model for editing
    name="Editor",
    instruction="""You are a senior editor.

    Your task:
    1. Review the article from {article_draft}
    2. Provide specific feedback on:
       - Clarity and readability
       - Grammar and style
       - Structure and flow
       - Factual accuracy
    3. Give a quality score out of 10
    4. Suggest 2-3 concrete improvements

    Be constructive and specific in your feedback.""",
    output_key="editor_feedback"  # Saves to state automatically
)

# Step 4: Publisher - Formats final output
publisher = LlmAgent(
    model='gemini-2.0-flash',
    name="Publisher",
    instruction="""You are a publishing specialist.

    Your task:
    1. Take the article from {article_draft}
    2. Apply the feedback from {editor_feedback}
    3. Format it with:
       - Eye-catching title
       - Section headers
       - Proper paragraph breaks
       - Conclusion section
    4. Produce the final, publication-ready version

    Output should be polished and professional."""
)

# Create the pipeline: Research → Write → Edit → Publish
content_pipeline = SequentialAgent(
    name="ContentPipeline",
    sub_agents=[researcher, writer, editor, publisher]
)

# Export for ADK
root_agent = content_pipeline


if __name__ == "__main__":
    print("=== Content Creation Pipeline ===\n")
    print("Sequential workflow: Researcher → Writer → Editor → Publisher\n")
    print("Each agent builds on the previous agent's output via shared state.\n")

    # Note: In actual use, you'd run this with adk web or Runner
    print("Try running with: adk web")
    print("Then type: 'Create an article about AI in Healthcare'")
    print("\nYou'll see each agent in the pipeline execute in sequence:")
    print("1. Researcher gathers information")
    print("2. Writer creates article")
    print("3. Editor provides feedback")
    print("4. Publisher formats final output")
