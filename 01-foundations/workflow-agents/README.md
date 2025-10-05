# Exercise 3: Workflow Agents

Learn to orchestrate multiple agents using Sequential, Parallel, and Loop patterns.

## Learning Objectives

- Understand workflow agents vs LLM agents
- Use SequentialAgent for step-by-step workflows
- Use ParallelAgent for concurrent execution
- Use LoopAgent for iterative tasks
- Build multi-agent systems

## What are Workflow Agents?

Workflow agents control the execution flow of other agents:

- **Deterministic**: Always execute in the same pattern
- **No LLM**: Don't use AI for orchestration decisions
- **Predictable**: You control exactly what happens when
- **Efficient**: No AI inference costs for orchestration

## Types of Workflow Agents

### 1. SequentialAgent
Executes agents **one after another**

**Use when:**
- Steps depend on previous results
- Order matters
- Building a pipeline

**Example:**
```
Research → Write → Edit → Publish
```

### 2. ParallelAgent
Executes agents **simultaneously**

**Use when:**
- Tasks are independent
- Want to save time
- Gathering multiple pieces of data

**Example:**
```
┌─ Get Weather ──┐
├─ Get News ─────┤→ Combine Results
└─ Get Stocks ───┘
```

### 3. LoopAgent
Executes agents **repeatedly** until condition met

**Use when:**
- Iterative refinement needed
- Quality threshold required
- Retry logic needed

**Example:**
```
Generate → Check Quality → (loop until good enough)
```

## Exercise Steps

### Example 1: Sequential Workflow

**Scenario:** Travel planning pipeline
1. Get destination info
2. Find flights
3. Book hotel

See `sequential_example.py`:

```python
from google.adk.agents import Agent, SequentialAgent

# Step 1: Research
research_agent = Agent(
    name="researcher",
    instruction="Research the destination and provide key info"
)

# Step 2: Flights
flight_agent = Agent(
    name="flight_finder",
    instruction="Find best flight options"
)

# Step 3: Hotel
hotel_agent = Agent(
    name="hotel_finder",
    instruction="Find suitable hotels"
)

# Combine in sequence
trip_planner = SequentialAgent(
    agents=[research_agent, flight_agent, hotel_agent]
)
```

### Example 2: Parallel Execution

**Scenario:** Morning briefing
- Weather (independent)
- News (independent)
- Calendar (independent)

See `parallel_example.py`:

```python
from google.adk.agents import Agent, ParallelAgent

weather_agent = Agent(name="weather", tools=[get_weather])
news_agent = Agent(name="news", tools=[get_news])
calendar_agent = Agent(name="calendar", tools=[get_events])

# Run all at once
morning_briefing = ParallelAgent(
    agents=[weather_agent, news_agent, calendar_agent]
)
```

**Result:** All three run simultaneously, saving time!

### Example 3: Iterative Loop

**Scenario:** Content refinement
Keep improving until quality score > 0.8

See `loop_example.py`:

```python
from google.adk.agents import Agent, LoopAgent

improver_agent = Agent(
    name="improver",
    instruction="Improve the content and rate quality 0-1",
    tools=[improve_text, rate_quality]
)

# Loop until good enough
refiner = LoopAgent(
    agent=improver_agent,
    termination_condition=lambda state: state.get("quality_score", 0) > 0.8
)
```

### Example 4: Complex Combination

Combine different workflow types:

```python
# 1. Parallel research
research_team = ParallelAgent(
    agents=[web_researcher, db_researcher, expert_agent]
)

# 2. Sequential processing
workflow = SequentialAgent(
    agents=[
        research_team,      # Parallel research
        synthesizer_agent,  # Combine results
        writer_agent,       # Create content
        editor_agent        # Final polish
    ]
)
```

## Running Examples

```bash
# Sequential workflow
python sequential_example.py

# Parallel execution
python parallel_example.py

# Loop example
python loop_example.py

# Complex workflow
python complex_workflow.py

# Or use web UI
adk web
```

## Challenges

### Challenge 1: Build a Content Pipeline
Create a sequential workflow:
1. Topic researcher (finds trending topics)
2. Content writer (writes article)
3. SEO optimizer (optimizes for search)
4. Editor (final review)

### Challenge 2: Data Gathering System
Create parallel agents to gather:
- Weather from API
- Stock prices
- News headlines
- Social media trends

Then synthesize into daily briefing.

### Challenge 3: Quality Refinement Loop
Create a loop that:
1. Generates a marketing slogan
2. Rates it 0-10
3. Improves if < 8
4. Stops when >= 8

## When to Use What?

| Pattern | Use Case | Example |
|---------|----------|---------|
| **Sequential** | Order matters | Research → Write → Edit |
| **Parallel** | Independent tasks | Get weather + news + stocks |
| **Loop** | Iterative improvement | Keep refining until quality met |
| **LLM Agent** | Dynamic decisions | Route to right specialist |

## Key Differences: Workflow vs LLM Agents

### Workflow Agents
- ✅ Deterministic
- ✅ Fast (no AI for orchestration)
- ✅ Predictable
- ✅ Cheaper (less AI calls)
- ❌ Not adaptive

### LLM Agents
- ✅ Adaptive
- ✅ Dynamic routing
- ✅ Context-aware decisions
- ❌ Non-deterministic
- ❌ More expensive

**Pro tip:** Combine both! Use LLM agent to decide strategy, then workflow agents to execute.

## Common Patterns

### Pattern 1: Fan-out/Fan-in
```python
# Fan-out: Parallel research
parallel_research = ParallelAgent(agents=[a1, a2, a3])

# Fan-in: Synthesize results
workflow = SequentialAgent(
    agents=[parallel_research, synthesizer]
)
```

### Pattern 2: Pipeline with Review
```python
workflow = SequentialAgent(
    agents=[
        creator_agent,
        reviewer_agent,
        publisher_agent
    ]
)
```

### Pattern 3: Retry Logic
```python
retry_loop = LoopAgent(
    agent=task_agent,
    termination_condition=lambda state: (
        state.get("success", False) or
        state.get("attempts", 0) > 3
    )
)
```

## Sharing Data Between Agents

Agents communicate via **state**:

```python
def researcher(state: dict) -> dict:
    # Do research
    state["research_results"] = results
    return {"message": "Research complete"}

def writer(state: dict) -> dict:
    # Access previous agent's data
    research = state.get("research_results", {})
    # Write content using research
    state["article"] = article
    return {"message": "Article written"}

workflow = SequentialAgent(agents=[researcher, writer])
```

## Troubleshooting

### Issue: Agents not sharing data
**Solution:** Use state to pass data:
```python
state["key"] = value  # In first agent
value = state.get("key")  # In second agent
```

### Issue: Parallel agents slower than expected
**Solution:**
- Check if tasks are truly independent
- Ensure no shared state conflicts
- Consider using Sequential if order matters

### Issue: Loop never terminates
**Solution:**
- Check termination condition logic
- Add maximum iteration limit
- Debug state values

## Files in This Exercise

- `sequential_example.py` - Step-by-step workflow
- `parallel_example.py` - Concurrent execution
- `loop_example.py` - Iterative refinement
- `complex_workflow.py` - Combined patterns
- `agent.py` - Main orchestrated agent

## Key Takeaways

✅ SequentialAgent = one after another (order matters)
✅ ParallelAgent = all at once (independent tasks)
✅ LoopAgent = repeat until condition (iterative)
✅ Use state to share data between agents
✅ Workflow agents are deterministic and efficient
✅ Combine patterns for complex workflows

---

**Next:** Move to `02-intermediate/multi-agent/` for advanced coordination!
