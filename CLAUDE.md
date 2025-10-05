# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

This is a **learning repository** for Google Agent Development Kit (ADK), designed for someone with Google Cloud Solutions Associate certification background. It's a 4-week hands-on curriculum organized progressively from basics to production deployment.

## Environment Setup

```bash
# Activate virtual environment (required)
source .venv/bin/activate

# Verify google-adk is installed
pip show google-adk

# Configure GCP authentication (required for running agents)
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID

# Set up environment variables
cp .env.example .env
# Edit .env with GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_LOCATION
```

## Running Agents

ADK agents must be in a folder with specific structure:
```
agent_folder/
├── __init__.py          # Exports root_agent
├── agent.py             # Defines root_agent variable
└── README.md           # Exercise instructions
```

### ADK CLI Commands

```bash
# Interactive web UI (recommended for learning)
adk web

# Run agent in terminal
adk run <agent_folder>
# Example: adk run 01-foundations/hello-agent

# Serve agent as API
adk serve

# Run evaluations
adk eval <agent_folder>
```

### Running Example Scripts

```bash
# Many exercises include standalone Python scripts
cd 01-foundations/tool-basics
python run_calculator.py
python run_weather.py
```

## Architecture

### Learning Path Structure

**Week 1 (Foundations):**
- `01-foundations/hello-agent/` - Basic agent creation (Agent class, instruction, model)
- `01-foundations/tool-basics/` - Tools as Python functions with docstrings
- `01-foundations/workflow-agents/` - Sequential, Parallel, and Loop orchestration

**Week 2 (Intermediate):** Folders exist but content needs to be created
**Week 3 (Advanced):** Folders exist but content needs to be created
**Week 4 (Capstone):** Folders exist but content needs to be created

### Agent Discovery Pattern

ADK discovers agents by looking for a variable named `root_agent` or `agent` in the module.

**Critical pattern:**
```python
# agent.py
from google.adk.agents import Agent

root_agent = Agent(
    name="agent_name",
    model="gemini-2.5-flash",  # or gemini-2.0-flash
    instruction="System prompt here",
    tools=[optional_tools]
)

# __init__.py
from .agent import root_agent
__all__ = ["root_agent"]
```

### Core ADK Concepts

**1. Agent Types:**
- `Agent` (LLM-based) - For dynamic, reasoning tasks
- `SequentialAgent` - Execute sub-agents in order
- `ParallelAgent` - Execute sub-agents concurrently
- `LoopAgent` - Iterative execution with termination condition

**2. Tools:**
- Python functions with comprehensive docstrings (agents read them!)
- Must have clear parameter names and type hints
- Should return structured data (dict) for complex results
- Handle errors gracefully (return error info, don't raise)

**3. Multi-Agent Communication:**
- Agents share data via `state` dictionary
- State is session-specific context
- Memory is for long-term, cross-session knowledge

### Documentation Structure

- `README.md` - Project overview and quick start
- `LEARNING_ROADMAP.md` - 4-week detailed curriculum with checkboxes
- `QUICK_START.md` - 10-minute setup guide
- `docs/CORE_CONCEPTS.md` - Agents, tools, orchestration reference
- `docs/GCP_SETUP.md` - Complete Google Cloud configuration
- `docs/BEST_PRACTICES.md` - Production patterns and anti-patterns

Each exercise folder has its own `README.md` with:
- Learning objectives
- Step-by-step instructions
- Challenges to extend the exercise
- Troubleshooting tips

## Key Development Patterns

### Creating New Agents

When creating new agent exercises:

1. **Create folder structure:**
```bash
mkdir -p 0X-phase/exercise-name
cd 0X-phase/exercise-name
touch __init__.py agent.py README.md
```

2. **agent.py must define root_agent:**
```python
from google.adk.agents import Agent

root_agent = Agent(
    name="descriptive_name",
    model="gemini-2.5-flash",
    instruction="Clear, detailed system prompt",
    tools=[list_of_tools]  # Optional
)
```

3. **__init__.py must export it:**
```python
from .agent import root_agent
__all__ = ["root_agent"]
```

4. **Add comprehensive README.md** following the pattern in existing exercises

### Tool Design Best Practices

**Good tool example:**
```python
def tool_name(param: str) -> dict:
    """Clear description of what this tool does.

    Explain when the agent should use this tool.
    Be specific about use cases.

    Args:
        param: Clear description of parameter

    Returns:
        Dictionary with status, data, and optional error
    """
    try:
        result = do_work(param)
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}
```

**Critical:** Docstrings are how agents understand when to use tools. Skip them and agents won't use the tool correctly.

### Workflow Agent Patterns

**Sequential (order matters):**
```python
SequentialAgent(
    name="my_sequential",
    sub_agents=[step1, step2, step3]
)
```

**Parallel (independent tasks):**
```python
ParallelAgent(
    name="my_parallel",
    sub_agents=[task1, task2, task3]
)
```

**Combined (common pattern):**
```python
SequentialAgent(
    name="workflow",
    sub_agents=[
        ParallelAgent(
            name="parallel_research",
            sub_agents=[research1, research2]
        ),
        synthesizer,
        formatter
    ]
)
```

## Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_agent.py

# ADK evaluation (for agent quality)
adk eval <agent_folder>
```

## Configuration Files

- `.env` - GCP project ID and location (not committed)
- `.env.example` - Template for environment variables
- `requirements.txt` - Python dependencies including `google-adk`

## Common Issues

**"No agent found" error:**
- Verify `__init__.py` exports `root_agent`
- Ensure variable is named `root_agent` or `agent`
- Check you're running from correct directory

**GCP authentication errors:**
- Run `gcloud auth application-default login`
- Set `GOOGLE_CLOUD_PROJECT` in `.env`
- Verify Vertex AI API is enabled

**Tool not being used:**
- Check docstring is comprehensive and clear
- Verify tool is in agent's `tools` list
- Try more explicit query that matches docstring

## Learning Progression

When helping users:
1. Start with `01-foundations/hello-agent` for absolute beginners
2. Progress to `tool-basics` for adding capabilities
3. Then `workflow-agents` for orchestration
4. Reference `docs/CORE_CONCEPTS.md` for explanations
5. Use `docs/BEST_PRACTICES.md` for production guidance

The repository is designed for progressive learning - each exercise builds on previous concepts.
