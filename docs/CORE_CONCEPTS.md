# Core Concepts of Google ADK

## 1. Agents

An **agent** is a self-contained execution unit designed to act autonomously to achieve specific goals.

### Agent Types

#### LLM Agents (Agent, LlmAgent)
- Powered by Large Language Models
- Non-deterministic and flexible
- Use natural language understanding
- Best for: Tasks requiring reasoning, planning, dynamic decision-making

```python
from google.adk.agents import Agent

agent = Agent(
    name="my_agent",
    model="gemini-2.0-flash",
    instruction="You are a helpful assistant",
    tools=[tool1, tool2]
)
```

#### Workflow Agents
- Deterministic control flow
- No LLM used for orchestration
- Predictable and reliable

**Sequential Agent**: Execute sub-agents in order
```python
from google.adk.agents import SequentialAgent

seq_agent = SequentialAgent(
    name="sequential_workflow",
    sub_agents=[agent1, agent2, agent3]
)
```

**Parallel Agent**: Execute sub-agents concurrently
```python
from google.adk.agents import ParallelAgent

parallel_agent = ParallelAgent(
    name="parallel_workflow",
    sub_agents=[agent1, agent2]
)
```

**Loop Agent**: Execute sub-agents iteratively
```python
from google.adk.agents import LoopAgent

loop_agent = LoopAgent(
    name="loop_workflow",
    agent=worker_agent,
    termination_condition=lambda state: state.get("done", False)
)
```

## 2. Tools

Tools enable agents to interact with the world beyond text generation.

### Tool Types

#### 1. Function Tools (Simple inline functions)
```python
def get_weather(city: str) -> dict:
    """Get weather information for a city.

    Args:
        city: The name of the city

    Returns:
        Weather information
    """
    return {"temp": 25, "condition": "sunny"}
```

#### 2. Built-in Tools
```python
from google.adk.tools import google_search, code_execution

agent = Agent(
    name="research_agent",
    tools=[google_search]
)
```

#### 3. Agent as Tool
```python
# Use another agent as a tool
root_agent = Agent(
    name="coordinator",
    tools=[specialized_agent]
)
```

### Tool Best Practices
- **Always include docstrings** - Agents use them to understand the tool
- **Clear parameter names** - Be explicit about what each parameter does
- **Return structured data** - Use dicts or Pydantic models
- **Handle errors gracefully** - Return error info instead of raising exceptions

## 3. Orchestration

Orchestration is how you coordinate multiple agents.

### Patterns

#### 1. Sequential Workflow
Use when: Steps must happen in order
```python
workflow = SequentialAgent(
    name="workflow",
    sub_agents=[research_agent, writer_agent, editor_agent]
)
```

#### 2. Parallel Execution
Use when: Tasks are independent
```python
parallel = ParallelAgent(
    name="parallel_tasks",
    sub_agents=[flight_agent, hotel_agent, restaurant_agent]
)
```

#### 3. LLM-Driven Delegation
Use when: Dynamic routing needed
```python
coordinator = Agent(
    name="coordinator",
    instruction="Route user requests to the right agent",
    tools=[agent1, agent2, agent3]  # Agents as tools
)
```

#### 4. Hierarchical
Use when: Complex systems with multiple levels
```python
# Top level
main_agent = Agent(tools=[sub_coordinator1, sub_coordinator2])

# Second level
sub_coordinator1 = Agent(tools=[worker1, worker2])

# Workers
worker1 = Agent(tools=[actual_tools])
```

## 4. Session & State Management

### Session
A **session** tracks a conversation thread between user and agent.

```python
from google.adk.sessions import InMemorySessionService

session_service = InMemorySessionService()
session = session_service.create_session(agent_name="my_agent")
```

### State
**State** is session-specific data (like a scratchpad for current conversation).

```python
# Agents can access and modify state
def my_tool(state: dict) -> dict:
    user_prefs = state.get("user_preferences", {})
    # ... use preferences
    state["last_query"] = "some value"
    return result
```

### Memory
**Memory** is long-term, searchable knowledge across sessions.

```python
from google.adk.memory import VertexAIMemoryBankService

memory = VertexAIMemoryBankService(
    project="your-project",
    location="us-central1"
)

# Store information
memory.add("User prefers vegetarian restaurants")

# Retrieve relevant info
relevant_info = memory.search("restaurants")
```

## 5. Evaluation

Testing and measuring agent performance.

### Test Files (Unit Testing)
Single-session testing:

```json
{
    "user_query": "What's 2+2?",
    "expected_tools": ["calculate"],
    "expected_response": "4"
}
```

### Evalset Files (Integration Testing)
Multi-turn conversations:

```json
{
    "turns": [
        {
            "user_query": "Remember my name is Alice",
            "expected_response": "I'll remember that"
        },
        {
            "user_query": "What's my name?",
            "expected_response": "Alice"
        }
    ]
}
```

### Metrics

**Tool Trajectory Score**: Did agent use the right tools?
**Response Match Score**: Is the response accurate? (uses ROUGE metric)

## 6. Key Principles

### 1. Modularity
Build specialized agents, not monoliths
```python
# Good: Specialized agents
weather_agent = Agent(name="weather", tools=[get_weather])
news_agent = Agent(name="news", tools=[get_news])

# Bad: One agent does everything
super_agent = Agent(tools=[get_weather, get_news, ...100 other tools])
```

### 2. Composition
Combine simple agents into complex systems
```python
assistant = Agent(
    name="assistant",
    tools=[weather_agent, news_agent, calendar_agent]
)
```

### 3. Evaluation First
Build testing alongside development
```python
# Write tests as you build
# tests/test_weather_agent.py
def test_weather_query():
    result = weather_agent.run("What's the weather in NYC?")
    assert "get_weather" in result.tool_calls
```

### 4. State Management
Share context between agents
```python
# Agent A writes to state
state["research_results"] = data

# Agent B reads from state
results = state.get("research_results")
```

## 7. Common Patterns

### Pattern 1: Coordinator/Dispatcher
```python
coordinator = Agent(
    name="coordinator",
    instruction="Route requests to specialists",
    tools=[specialist1, specialist2, specialist3]
)
```

### Pattern 2: Review/Critique
```python
workflow = SequentialAgent(
    agents=[
        writer_agent,      # Creates content
        reviewer_agent,    # Reviews and suggests improvements
        editor_agent       # Makes final edits
    ]
)
```

### Pattern 3: Parallel Fan-Out/Gather
```python
# Research multiple sources simultaneously
research = ParallelAgent(
    agents=[web_search_agent, db_query_agent, api_agent]
)

# Then synthesize results
synthesizer = Agent(
    name="synthesizer",
    instruction="Combine all research into coherent summary"
)

workflow = SequentialAgent(agents=[research, synthesizer])
```

### Pattern 4: Iterative Refinement
```python
refinement = LoopAgent(
    agent=improver_agent,
    termination_condition=lambda state: state.get("quality_score", 0) > 0.9
)
```

---

## Quick Reference

| Concept | What It Is | When to Use |
|---------|-----------|-------------|
| **Agent** | Autonomous execution unit | Main building block |
| **Tool** | Capability for agents | When agent needs to DO something |
| **Sequential** | Run agents in order | Steps depend on previous results |
| **Parallel** | Run agents concurrently | Independent tasks |
| **Loop** | Repeat until condition | Iterative improvement |
| **Session** | Conversation thread | Track user interactions |
| **State** | Current context | Share data in current conversation |
| **Memory** | Long-term knowledge | Remember across sessions |
| **Evaluation** | Performance testing | Ensure quality |

---

**Next**: Check `GCP_SETUP.md` for Google Cloud configuration
