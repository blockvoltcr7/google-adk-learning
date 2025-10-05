"""
Long-term Memory Example
Demonstrates using Memory Bank for cross-session knowledge recall.
"""

import asyncio
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.memory import InMemoryMemoryService
from google.genai.types import Content, Part


# Create simple knowledge agent
knowledge_agent = LlmAgent(
    model='gemini-2.0-flash',
    name="KnowledgeAgent",
    instruction="""You are a knowledge assistant.

    When users tell you facts, acknowledge them warmly.
    When users ask questions, provide helpful answers.

    Be conversational and friendly."""
)


async def main():
    """Demonstrate long-term memory across sessions."""

    print("=== Long-term Memory Example ===\n")

    # Create services
    session_service = InMemorySessionService()
    memory_service = InMemoryMemoryService()

    # Create agent with memory search capability
    memory_tool = memory_service.create_memory_tool()

    recall_agent = LlmAgent(
        model='gemini-2.0-flash',
        name="RecallAgent",
        instruction="""You are an assistant with long-term memory.

        When answering questions:
        1. First search your memory using the search_memory tool
        2. Use any relevant information you find
        3. If memory has the answer, use it
        4. If not, say you don't have that information yet

        Be helpful and leverage your memory!""",
        tools=[memory_tool]
    )

    APP_NAME = "learning_app"
    USER_ID = "student_123"

    # Runner for learning (capturing info)
    learn_runner = Runner(
        agent=knowledge_agent,
        app_name=APP_NAME,
        session_service=session_service,
        memory_service=memory_service
    )

    # Runner for recall (using memory)
    recall_runner = Runner(
        agent=recall_agent,
        app_name=APP_NAME,
        session_service=session_service,
        memory_service=memory_service
    )

    print("--- Phase 1: Learning (Capture Information) ---\n")

    # Conversation 1: User shares information
    conversations = [
        "My favorite programming language is Python",
        "I'm learning machine learning and AI",
        "I scored 95 on my last Python quiz",
        "I work as a software engineer at TechCorp"
    ]

    for message in conversations:
        print(f"User: {message}")
        session = await learn_runner.run_async(
            user_id=USER_ID,
            new_message=Content(parts=[Part(text=message)])
        )
        print(f"Agent: {session.final_response.parts[0].text}\n")

        # Save this conversation to long-term memory
        await memory_service.add_session_to_memory(session.session)
        print("  → Saved to long-term memory\n")

    print("\n--- Phase 2: Recall (New Sessions, Use Memory) ---\n")

    # New sessions - agent should recall from memory
    recall_queries = [
        "What is my favorite programming language?",
        "What am I learning right now?",
        "How did I do on my Python quiz?",
        "Where do I work?"
    ]

    for query in recall_queries:
        print(f"User: {query}")

        # Create NEW session each time
        session = await recall_runner.run_async(
            user_id=USER_ID,
            # No session_id = brand new session
            new_message=Content(parts=[Part(text=query)])
        )

        print(f"Agent: {session.final_response.parts[0].text}\n")

    print("\n--- Phase 3: Semantic Search (Different Wording) ---\n")

    # Ask questions with different wording
    semantic_queries = [
        "Which language do I like the most?",  # Similar to "favorite language"
        "What's my quiz grade?",                # Similar to "quiz score"
        "What company am I at?"                 # Similar to "where do I work"
    ]

    for query in semantic_queries:
        print(f"User: {query}")

        session = await recall_runner.run_async(
            user_id=USER_ID,
            new_message=Content(parts=[Part(text=query)])
        )

        print(f"Agent: {session.final_response.parts[0].text}\n")

    print("✅ Notice: Agent finds relevant memories even with different wording!\n")

    print("--- Direct Memory Search Demo ---\n")

    # Show direct memory search
    search_queries = ["programming language", "quiz", "TechCorp"]

    for search_query in search_queries:
        print(f"Searching memory for: '{search_query}'")

        results = await memory_service.search_memory(
            app_name=APP_NAME,
            user_id=USER_ID,
            query=search_query
        )

        print(f"  Found {len(results)} results")
        for i, result in enumerate(results[:2], 1):  # Show top 2
            print(f"  {i}. {result}")

        print()

    print("=" * 60)
    print("\n📚 Key Learnings:")
    print("  1. Memory persists across sessions")
    print("  2. Semantic search finds relevant info (not just keyword matching)")
    print("  3. Agents can search their own memory with memory_tool")
    print("  4. Different users have isolated memories (user_id scoping)")
    print("  5. Sessions should be saved to memory after important conversations")

    print("\n💡 Production Tips:")
    print("  • Use VertexAIMemoryBankService for production")
    print("  • It provides true semantic search powered by AI")
    print("  • InMemoryMemoryService is simpler (basic keyword matching)")
    print("  • Save to memory strategically (not every message)")
    print("  • Consider privacy: don't store sensitive data in memory")


if __name__ == "__main__":
    print("This example demonstrates:")
    print("  • Saving sessions to long-term memory")
    print("  • Searching memory semantically")
    print("  • Agent self-recall with memory_tool")
    print("  • Cross-session knowledge persistence\n")

    asyncio.run(main())
