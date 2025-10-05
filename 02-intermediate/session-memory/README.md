# Exercise 5: Session & Memory Management

Learn to build stateful agents that remember context across conversations.

## Learning Objectives

- Understand sessions, state, and memory
- Implement multi-turn conversations with context
- Use state prefixes (session, user, app, temp)
- Work with session services (InMemory, Database, VertexAI)
- Implement long-term memory with Memory Bank
- Build production-ready stateful agents

## What is Session & Memory Management?

ADK separates context into three layers:

### 1. **Session** - Conversation Container
A session tracks a single conversation thread between a user and an agent.

**Contains:**
- Events (messages, tool calls, responses)
- State (current conversation data)
- Metadata (timestamps, user_id, session_id)

### 2. **State** - Short-term Context
State is like a "scratchpad" for the current conversation.

**Scopes with prefixes:**
```python
state['step'] = 'booking'                    # Session scope
state['user:language'] = 'en'                # User scope (across sessions)
state['app:discount_code'] = 'SAVE20'        # App scope (all users)
state['temp:api_response'] = data            # Temporary (discarded after turn)
```

### 3. **Memory** - Long-term Knowledge
Memory stores information across sessions for intelligent recall.

**Use cases:**
- Remember user preferences
- Recall past interactions
- Build knowledge base
- Semantic search across conversations

## Key Concepts

### State Prefixes

| Prefix | Scope | Lifetime | Example |
|--------|-------|----------|---------|
| *(none)* | Session | Current conversation | `state['cart_items']` |
| `user:` | User | All sessions for user | `state['user:timezone']` |
| `app:` | Application | All users | `state['app:version']` |
| `temp:` | Invocation | Current turn only | `state['temp:raw_data']` |

### Session Services

**Development: InMemorySessionService**
```python
from google.adk.sessions import InMemorySessionService

session_service = InMemorySessionService()
# Data lost on restart - dev only!
```

**Production: DatabaseSessionService**
```python
from google.adk.sessions import DatabaseSessionService

# PostgreSQL, MySQL, or SQLite
session_service = DatabaseSessionService(
    db_url="postgresql://user:pass@host/db"
)
```

**Production: VertexAiSessionService**
```python
from google.adk.sessions import VertexAiSessionService

session_service = VertexAiSessionService(
    project="PROJECT_ID",
    location="us-central1"
)
```

### Memory Services

**Development: InMemoryMemoryService**
```python
from google.adk.memory import InMemoryMemoryService

memory_service = InMemoryMemoryService()
# Basic keyword matching
```

**Production: VertexAIMemoryBankService**
```python
from google.adk.memory import VertexAiMemoryBankService

memory_service = VertexAiMemoryBankService(
    project="PROJECT_ID",
    location="us-central1",
    agent_engine_id="ENGINE_ID"
)
# Semantic search with AI!
```

## Exercise Files

### File 1: `agent.py` - Personal Assistant

Stateful personal assistant that:
- Remembers user preferences
- Tracks conversation context
- Maintains todo list in state
- Uses multiple state scopes

### File 2: `multi_turn_example.py` - Conversation Persistence

Demonstrates:
- Multi-turn conversations
- Session resumption
- State persistence
- Context awareness

### File 3: `memory_example.py` - Long-term Memory

Shows:
- Adding information to memory
- Searching memory semantically
- Cross-session knowledge recall
- Building a knowledge base

## Running the Exercises

```bash
# Personal assistant with state
adk web
# Select "session-memory"
# Try: "My name is Alice" then "What's my name?"

# Multi-turn conversation example
python multi_turn_example.py

# Long-term memory example
python memory_example.py
```

## State Management Patterns

### Pattern 1: User Preferences

```python
from google.adk.tools import ToolContext

def save_preference(key: str, value: str, tool_context: ToolContext):
    """Save user preference across sessions."""
    tool_context.state[f'user:{key}'] = value
    return {"status": "saved", "key": key, "value": value}

agent = LlmAgent(
    name="PreferenceManager",
    instruction="Remember user preferences like timezone, language, etc.",
    tools=[save_preference]
)
```

### Pattern 2: Multi-Step Workflow

```python
# Agent tracks which step user is on
agent = LlmAgent(
    name="BookingAgent",
    instruction="""Track booking progress in state['booking_step'].

    Steps: 'select_flight' → 'choose_seat' → 'payment' → 'confirmation'

    Always check current step and guide user to next step."""
)
```

### Pattern 3: Shopping Cart

```python
def add_to_cart(item: str, tool_context: ToolContext):
    """Add item to shopping cart (persists across page reloads)."""
    cart = tool_context.state.get('cart_items', [])
    cart.append(item)
    tool_context.state['cart_items'] = cart
    return {"cart": cart, "count": len(cart)}
```

### Pattern 4: Long-term Learning

```python
from google.adk.runners import Runner

# Capture conversation
session = await runner.run_async(
    user_id="user123",
    new_message=Content(parts=[Part(text="I'm allergic to peanuts")])
)

# Save to long-term memory
await memory_service.add_session_to_memory(session.session)

# Later, in different session
# Agent can recall: "You mentioned you're allergic to peanuts"
```

## Working with State

### Reading State in Tools

```python
from google.adk.tools import ToolContext

def check_cart(tool_context: ToolContext):
    """Check items in shopping cart."""
    cart_items = tool_context.state.get('cart_items', [])
    user_language = tool_context.state.get('user:language', 'en')

    return {
        "items": cart_items,
        "count": len(cart_items),
        "language": user_language
    }
```

### Reading State in Agents

```python
# Use template syntax {variable_name}
agent = LlmAgent(
    name="Greeter",
    instruction="""Greet the user.

    If you know their name from {user:name}, use it.
    Otherwise, ask for their name and save it."""
)
```

### Updating State from Tools

```python
from google.adk.tools import ToolContext

def update_profile(name: str, email: str, tool_context: ToolContext):
    """Update user profile (persists across sessions)."""
    tool_context.state['user:name'] = name
    tool_context.state['user:email'] = email
    tool_context.state['profile_updated'] = True  # Session-scoped

    return {"status": "updated"}
```

### Automatic State Updates with output_key

```python
agent = LlmAgent(
    name="Analyzer",
    instruction="Analyze the data and return insights",
    output_key="analysis_results"  # Auto-saves to state['analysis_results']
)
```

## Memory Bank Usage

### Adding to Memory

```python
import asyncio
from google.adk.memory import InMemoryMemoryService
from google.adk.runners import Runner
from google.genai.types import Content, Part

memory_service = InMemoryMemoryService()

# Have conversation
session = await runner.run_async(
    user_id="user123",
    new_message=Content(parts=[Part(text="My favorite color is blue")])
)

# Save to long-term memory
await memory_service.add_session_to_memory(session.session)
```

### Searching Memory

```python
# Later, search memory
results = await memory_service.search_memory(
    app_name="personal_assistant",
    user_id="user123",
    query="favorite color"
)

# Results will find "My favorite color is blue" semantically
```

### Memory Tool for Agents

```python
# Add memory search tool to agent
memory_tool = memory_service.create_memory_tool()

agent = LlmAgent(
    name="KnowledgeableAssistant",
    instruction="Answer questions using memory when relevant",
    tools=[memory_tool]  # Agent can search its own memory!
)
```

## Session Lifecycle

```
1. Start/Resume Session
   ↓
2. Load Previous State (if resuming)
   ↓
3. User Sends Message
   ↓
4. Agent Processes (reads state, calls tools)
   ↓
5. Tools Update State
   ↓
6. Agent Generates Response
   ↓
7. Save Events + State Changes
   ↓
8. (Optional) Save to Long-term Memory
   ↓
9. Next Turn or End Session
```

## Challenges

### Challenge 1: Todo List Manager

Build an agent that:
- Adds todos to state['user:todos']
- Lists current todos
- Marks todos complete
- Persists across sessions
- Remembers user's todo preferences

### Challenge 2: Customer Profile Manager

Create an agent that:
- Collects user information over multiple turns
- Saves to user-scoped state
- Recalls information in later conversations
- Updates profile when new info provided
- Handles data privacy appropriately

### Challenge 3: Learning Assistant

Build an assistant that:
- Tracks which topics user has studied
- Saves quiz scores to memory
- Recalls past performance
- Provides personalized recommendations
- Remembers learning preferences

### Challenge 4: Shopping Cart Persistence

Create a shopping agent:
- Maintains cart in session state
- Saves user preferences (size, brand) to user state
- Applies global discount codes from app state
- Persists cart across page reloads
- Handles checkout workflow

## Best Practices

### ✅ DO:

- Use **InMemorySessionService** for development and testing
- Use **DatabaseSessionService** or **VertexAiSessionService** for production
- Choose appropriate state prefixes for scope
- Update state via **ToolContext**, never directly
- Save important conversations to **Memory Bank**
- Share session_service instance across runners
- Use **memory tool** for agent self-recall

### ❌ DON'T:

- Modify `session.state` directly (breaks persistence)
- Use InMemorySessionService in production
- Store large binary data in state (use artifacts)
- Forget to save sessions to memory for long-term recall
- Mix different memory service types
- Store sensitive data without encryption

## Common Patterns

### Multi-Turn Booking Flow

```python
agent = LlmAgent(
    name="BookingAgent",
    instruction="""Multi-step booking process.

    Track progress in state['booking_step']:
    1. 'destination' - Get destination
    2. 'dates' - Get travel dates
    3. 'preferences' - Get preferences
    4. 'confirm' - Confirm booking

    Always check current step and guide to next."""
)
```

### User Profile Building

```python
def update_user_info(field: str, value: str, tool_context: ToolContext):
    """Update user profile field."""
    tool_context.state[f'user:profile_{field}'] = value
    return {"updated": field}

agent = LlmAgent(
    name="ProfileBuilder",
    instruction="Collect user information over multiple conversations",
    tools=[update_user_info]
)
```

### Knowledge Accumulation

```python
# Agent learns over time
async def learn_and_remember(user_query, user_id):
    # Process query
    session = await runner.run_async(
        user_id=user_id,
        new_message=Content(parts=[Part(text=user_query)])
    )

    # Save to memory for future recall
    await memory_service.add_session_to_memory(session.session)

    return session.final_response
```

## Debugging Sessions

### View Session Data

```bash
# Web UI
adk web
# Go to Events tab to see:
# - All messages
# - Tool calls
# - State changes
# - Agent transfers
```

### Programmatic Inspection

```python
# After running agent
session = await runner.run_async(...)

print("Session ID:", session.session.session_id)
print("State:", session.session.state)
print("Events:", len(session.session.events))
```

## Production Considerations

### Database Session Service

```python
import os

# Use environment variables
db_url = os.getenv('DATABASE_URL')

session_service = DatabaseSessionService(db_url=db_url)

# For Cloud SQL (GCP)
db_url = f"postgresql+pg8000://{user}:{password}@/{database}?unix_sock=/cloudsql/{instance}/.s.PGSQL.5432"
```

### Vertex AI Integration

```python
from google.adk.sessions import VertexAiSessionService
from google.adk.memory import VertexAiMemoryBankService

# Production setup
session_service = VertexAiSessionService(
    project=os.getenv('GOOGLE_CLOUD_PROJECT'),
    location=os.getenv('GOOGLE_CLOUD_LOCATION')
)

memory_service = VertexAiMemoryBankService(
    project=os.getenv('GOOGLE_CLOUD_PROJECT'),
    location=os.getenv('GOOGLE_CLOUD_LOCATION'),
    agent_engine_id=os.getenv('AGENT_ENGINE_ID')
)
```

## Key Takeaways

✅ **Sessions** track conversation threads with events and state
✅ **State** provides short-term context within and across sessions
✅ **Memory** enables long-term, semantic knowledge recall
✅ **Prefixes** control state scope (session/user/app/temp)
✅ **Services** vary for dev (InMemory) vs prod (Database/VertexAI)
✅ **ToolContext** is the correct way to read and update state
✅ **Memory Bank** enables intelligent, AI-powered recall

---

**Next:** Move to `02-intermediate/evaluation/` to learn testing!
