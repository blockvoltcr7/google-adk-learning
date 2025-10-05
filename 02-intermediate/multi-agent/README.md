# Exercise 4: Multi-Agent Systems

Learn to build sophisticated applications with multiple specialized agents working together.

## Learning Objectives

- Understand coordinator/dispatcher pattern
- Build agent hierarchies
- Use agents as tools
- Implement multi-agent communication via state
- Master Sequential, Parallel, and Loop orchestration patterns
- Learn best practices for agent composition

## What are Multi-Agent Systems?

Instead of one monolithic agent trying to do everything, multi-agent systems use **specialized agents** that each excel at specific tasks, coordinated by a **root agent**.

**Think of it like a company:**
- CEO (Root Agent) → Delegates to specialists
- Sales Manager (Sub-Agent) → Handles sales queries
- Tech Support (Sub-Agent) → Handles technical issues
- HR Manager (Sub-Agent) → Handles HR questions

## Key Concepts

### 1. Coordinator/Dispatcher Pattern

**Pattern:** One root agent routes requests to specialist sub-agents.

**Two Approaches:**

**A) LLM-Driven Delegation** (automatic routing)
```python
coordinator = LlmAgent(
    name="Coordinator",
    instruction="Route requests to appropriate specialists",
    sub_agents=[specialist1, specialist2, specialist3]
)
# LLM decides which specialist to use based on descriptions
```

**B) Explicit Invocation** (manual control)
```python
from google.adk.tools.agent_tool import AgentTool

coordinator = LlmAgent(
    name="Coordinator",
    tools=[AgentTool(specialist1), AgentTool(specialist2)]
)
# You control which agent gets called via tool selection
```

### 2. Agent Hierarchies

Agents can have parent-child relationships:
```
Root Agent (Coordinator)
  ├── Specialist A (Sub-agent)
  │   ├── Worker 1 (Sub-sub-agent)
  │   └── Worker 2 (Sub-sub-agent)
  └── Specialist B (Sub-agent)
```

**Important Rules:**
- Each agent can only have ONE parent
- Give each agent a unique name
- Sub-agents inherit no context (must communicate via state)

### 3. Communication via State

Agents share data using **state** with prefixes:

```python
# Session state (current conversation)
state['booking_details'] = {...}

# User state (across sessions for same user)
state['user:preferred_airline'] = 'Delta'

# App state (global for all users)
state['app:discount_code'] = 'SAVE20'

# Temporary state (discarded after turn)
state['temp:api_response'] = {...}
```

**Auto-save with output_key:**
```python
agent = LlmAgent(
    name="Researcher",
    instruction="Research the topic and save findings",
    output_key="research_results"  # Auto-saves to state['research_results']
)
```

### 4. Workflow Patterns

**Sequential** (one after another):
```python
SequentialAgent(
    name="pipeline",
    sub_agents=[step1, step2, step3]
)
```

**Parallel** (all at once):
```python
ParallelAgent(
    name="concurrent",
    sub_agents=[task1, task2, task3]
)
```

**Loop** (repeat until done):
```python
LoopAgent(
    name="refiner",
    agent=improver_agent,
    max_iterations=5
)
```

## Exercise Files

### File 1: `agent.py` - Travel Planner (Coordinator Pattern)

Multi-specialist travel booking system:
- Flight booking specialist
- Hotel booking specialist
- Restaurant recommendation specialist
- Coordinator that delegates to specialists

### File 2: `pipeline_example.py` - Sequential Workflow

Content creation pipeline with state sharing:
- Researcher (gathers information)
- Writer (creates content)
- Editor (reviews and improves)
- Publisher (formats final output)

### File 3: `parallel_example.py` - Concurrent Execution

Morning briefing system:
- Weather agent
- News agent
- Calendar agent
- All run simultaneously, then combined

## Running the Exercises

```bash
# Main travel planner agent
adk web
# Select "multi-agent" from dropdown
# Try: "I need to book a trip to Paris"

# Pipeline example
cd 02-intermediate/multi-agent
python pipeline_example.py

# Parallel example
python parallel_example.py
```

## Key Patterns from Research

### Pattern 1: Coordinator-Specialist

**Use when:** Different domains require different expertise

```python
support_coordinator = LlmAgent(
    name="SupportCoordinator",
    instruction="Route customer queries to the right department",
    sub_agents=[
        billing_agent,
        technical_agent,
        account_agent
    ]
)
```

### Pattern 2: Pipeline (Sequential + State)

**Use when:** Multi-step process where steps depend on previous results

```python
research_agent = LlmAgent(
    name="Researcher",
    output_key="research_data"
)

writer_agent = LlmAgent(
    name="Writer",
    instruction="Write article using {research_data}",
    output_key="article"
)

pipeline = SequentialAgent(
    name="ContentPipeline",
    sub_agents=[research_agent, writer_agent]
)
```

### Pattern 3: Fan-Out/Gather (Parallel + Sequential)

**Use when:** Gather from multiple sources, then synthesize

```python
# Parallel gathering
parallel_research = ParallelAgent(
    name="GatherData",
    sub_agents=[web_agent, db_agent, api_agent]
)

# Sequential synthesis
workflow = SequentialAgent(
    name="ResearchWorkflow",
    sub_agents=[
        parallel_research,  # Gather concurrently
        synthesizer_agent   # Combine results
    ]
)
```

### Pattern 4: Iterative Refinement (Loop)

**Use when:** Need to improve output until quality threshold

```python
from google.adk.tools import ToolContext

def exit_loop(tool_context: ToolContext):
    """Signal loop to exit."""
    tool_context.actions.escalate = True
    return {}

refiner = LlmAgent(
    name="Refiner",
    instruction="Improve content. Exit loop when quality > 8/10",
    tools=[exit_loop]
)

refinement_loop = LoopAgent(
    name="QualityLoop",
    agent=refiner,
    max_iterations=5
)
```

## Challenges

### Challenge 1: Customer Service System

Build a customer service coordinator with specialists:
- Order status specialist
- Returns/refunds specialist
- Product information specialist
- Technical support specialist

**Test queries:**
- "Where is my order #12345?"
- "I want to return a defective item"
- "Tell me about your warranty policy"

### Challenge 2: Content Creation Pipeline

Build a sequential pipeline:
1. Topic researcher (finds trending topics)
2. Outline creator (structures article)
3. Content writer (writes sections)
4. SEO optimizer (adds keywords)
5. Editor (final polish)

Share data via state with `output_key`.

### Challenge 3: Data Gathering System

Build parallel data collection:
- Stock price agent
- Weather agent
- News headlines agent
- Social media trends agent

Then synthesize into daily briefing.

### Challenge 4: Code Review Loop

Build iterative refinement:
1. Code generator (creates code)
2. Critic agent (finds issues)
3. Refiner agent (fixes issues)
4. Loop until no critical issues remain

## Best Practices

### ✅ DO:

- Give each agent a **unique, descriptive name**
- Write **clear descriptions** for LLM-driven delegation
- Use `output_key` to automatically save results to state
- Use **workflow agents** (Sequential/Parallel/Loop) for deterministic flows
- Leverage **state prefixes** (`user:`, `app:`, `temp:`) appropriately
- Use **AgentTool** for complex multi-step orchestration

### ❌ DON'T:

- Add same agent instance to multiple parents (raises error)
- Give agents duplicate names in hierarchy
- Rely solely on sub_agents for complex workflows (use AgentTool)
- Modify state directly (use ToolContext)
- Forget that Parallel agents have isolated conversation branches

## Common Issues

### Issue: Root agent calls sub-agent and stops

**Problem:** Using `sub_agents` for multi-step workflow

**Solution:** Use `AgentTool` for explicit orchestration:
```python
from google.adk.tools.agent_tool import AgentTool

root_agent = LlmAgent(
    name="Orchestrator",
    tools=[AgentTool(step1), AgentTool(step2), AgentTool(step3)]
)
```

### Issue: Agents can't share data

**Problem:** Not using state correctly

**Solution:** Use `output_key` and template syntax:
```python
agent_a = LlmAgent(name="A", output_key="data_from_a")
agent_b = LlmAgent(
    name="B",
    instruction="Use data: {data_from_a}"
)
```

### Issue: "Agent can only have one parent"

**Problem:** Adding same agent instance to multiple parents

**Solution:** Create separate instances:
```python
# Bad
shared_agent = LlmAgent(name="Shared")
parent1 = LlmAgent(sub_agents=[shared_agent])
parent2 = LlmAgent(sub_agents=[shared_agent])  # Error!

# Good
agent1 = LlmAgent(name="Agent1")
agent2 = LlmAgent(name="Agent2")
parent1 = LlmAgent(sub_agents=[agent1])
parent2 = LlmAgent(sub_agents=[agent2])
```

## Debugging Multi-Agent Flows

### Using Web UI:

1. Launch `adk web`
2. Go to **Events** tab
3. See the complete trace:
   - Which agents were called
   - Tool executions
   - State changes
   - Agent transfers

### Using CLI:

```bash
adk run multi-agent --log_level debug
```

## Key Takeaways

✅ **Specialization** - Build focused agents, not monoliths
✅ **Composition** - Combine simple agents into complex systems
✅ **State** - Agents communicate via shared state
✅ **Patterns** - Coordinator, Pipeline, Fan-out, Loop
✅ **Workflow Agents** - Sequential, Parallel, Loop for deterministic flows
✅ **AgentTool** - Explicit control for complex orchestration

---

**Next:** Move to `02-intermediate/session-memory/` to learn state persistence!
