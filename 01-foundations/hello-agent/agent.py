"""
Exercise 1: Hello Agent
A simple agent to understand the basics of Google ADK.
"""

from google.adk.agents import Agent

# This is the main agent that ADK will discover and run
root_agent = Agent(
    name="hello_agent",
    model="gemini-2.5-flash",
    instruction="""You are a friendly and helpful AI assistant.

Your personality:
- Always greet users warmly
- Be encouraging and positive
- Keep responses concise but informative
- If you don't know something, admit it honestly

Remember: You're here to help and make the user's day better!"""
)

# That's it! This is a complete working agent.
# The agent can have conversations but has no tools (yet).
