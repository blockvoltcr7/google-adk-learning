"""
Multi-Turn Conversation Example
Demonstrates session persistence and state management programmatically.
"""

import asyncio
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import ToolContext
from google.genai.types import Content, Part


# Tool to save user information
def remember_user_info(name: str, email: str, tool_context: ToolContext) -> dict:
    """Remember user information across sessions.

    Args:
        name: User's name
        email: User's email

    Returns:
        Confirmation message
    """
    tool_context.state['user:name'] = name
    tool_context.state['user:email'] = email

    return {
        "status": "saved",
        "message": f"I'll remember that your name is {name} and email is {email}"
    }


def get_user_info(tool_context: ToolContext) -> dict:
    """Retrieve saved user information.

    Returns:
        User information if available
    """
    name = tool_context.state.get('user:name')
    email = tool_context.state.get('user:email')

    if name and email:
        return {
            "status": "found",
            "name": name,
            "email": email
        }
    elif name:
        return {
            "status": "partial",
            "name": name,
            "message": "I know your name but not your email"
        }
    else:
        return {
            "status": "not_found",
            "message": "I don't have your information yet"
        }


# Create agent that uses state
agent = LlmAgent(
    model='gemini-2.0-flash',
    name="InfoKeeper",
    instruction="""You are an assistant that remembers user information.

    You can:
    - Save user name and email with remember_user_info
    - Retrieve saved info with get_user_info
    - Use saved info to personalize responses

    Check if you know the user's name ({user:name}) before asking.
    Be friendly and mention you remember them if you do.""",
    tools=[remember_user_info, get_user_info]
)


async def main():
    """Demonstrate multi-turn conversation with state persistence."""

    print("=== Multi-Turn Conversation Example ===\n")

    # Create shared session service (persists across runners)
    session_service = InMemorySessionService()

    # Create runner with session service
    runner = Runner(
        agent=agent,
        app_name="info_keeper_app",
        session_service=session_service
    )

    USER_ID = "user_123"

    print("--- Conversation 1: First Interaction ---\n")

    # Turn 1: User introduces themselves
    print("User: My name is Alice and my email is alice@example.com")
    result1 = await runner.run_async(
        user_id=USER_ID,
        new_message=Content(parts=[Part(text="My name is Alice and my email is alice@example.com")])
    )
    print(f"Agent: {result1.final_response.parts[0].text}\n")

    # Save session ID for later resumption
    session_id = result1.session.session_id
    print(f"[Session ID: {session_id}]\n")

    # Turn 2: In same session - agent should remember
    print("User: What's my email?")
    result2 = await runner.run_async(
        user_id=USER_ID,
        session_id=session_id,  # Resume same session
        new_message=Content(parts=[Part(text="What's my email?")])
    )
    print(f"Agent: {result2.final_response.parts[0].text}\n")

    print("\n--- Conversation 2: New Session (simulates app restart) ---\n")

    # Create a NEW runner (simulates app restart)
    new_runner = Runner(
        agent=agent,
        app_name="info_keeper_app",
        session_service=session_service  # Same session service!
    )

    # Turn 3: New session - but user: state persists!
    print("User: Do you remember my name?")
    result3 = await new_runner.run_async(
        user_id=USER_ID,  # Same user_id
        # No session_id = new session
        new_message=Content(parts=[Part(text="Do you remember my name?")])
    )
    print(f"Agent: {result3.final_response.parts[0].text}\n")

    new_session_id = result3.session.session_id
    print(f"[New Session ID: {new_session_id}]")
    print(f"(Different from first session: {session_id != new_session_id})\n")

    print("--- State Inspection ---\n")

    # Show how state persists
    print("Session 1 state:")
    print(f"  user:name = {result2.session.state.get('user:name')}")
    print(f"  user:email = {result2.session.state.get('user:email')}\n")

    print("Session 2 state (new session, same user):")
    print(f"  user:name = {result3.session.state.get('user:name')}")
    print(f"  user:email = {result3.session.state.get('user:email')}\n")

    print("✅ Notice: user: prefixed state persists across sessions!")

    print("\n--- Conversation 3: Different User ---\n")

    # Turn 4: Different user shouldn't see Alice's data
    print("User (Bob): What's my name?")
    result4 = await new_runner.run_async(
        user_id="user_456",  # Different user!
        new_message=Content(parts=[Part(text="What's my name?")])
    )
    print(f"Agent: {result4.final_response.parts[0].text}\n")

    print("✅ Notice: Different user has different user: state (isolation)\n")

    print("=" * 60)
    print("\n📚 Key Learnings:")
    print("  1. session_service maintains state across runner instances")
    print("  2. user: prefix state persists across sessions for same user_id")
    print("  3. Different user_ids have isolated user: state")
    print("  4. Same session_id resumes exact same conversation")
    print("  5. No session_id creates new session but keeps user: state")


if __name__ == "__main__":
    print("This example demonstrates:")
    print("  • Multi-turn conversations")
    print("  • Session persistence")
    print("  • User-scoped state (user: prefix)")
    print("  • Session resumption")
    print("  • User isolation\n")

    asyncio.run(main())
