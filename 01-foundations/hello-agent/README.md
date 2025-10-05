# Exercise 1: Hello Agent

Welcome to your first ADK agent! This exercise introduces the basics of creating an agent.

## Learning Objectives

- Create your first agent
- Understand agent configuration
- Test agents using the web UI
- Run agents from command line

## Prerequisites

Ensure you've completed setup:
```bash
# Virtual environment activated
source .venv/bin/activate

# google-adk installed
pip show google-adk
```

## Exercise Steps

### Step 1: Create Basic Agent

Look at `agent.py` - this is a minimal agent:

```python
from google.adk.agents import Agent

# Create the simplest possible agent
root_agent = Agent(
    name="hello_agent",
    model="gemini-2.0-flash",
    instruction="You are a friendly assistant. Always greet users warmly."
)
```

**Key concepts:**
- `name`: Identifier for your agent
- `model`: Which LLM to use (gemini-2.0-flash is fast and cheap)
- `instruction`: System prompt that guides agent behavior

### Step 2: Run the Agent

Try different ways to run your agent:

**Option 1: Web UI (Recommended for learning)**
```bash
adk web
```
- Opens browser interface
- Interactive testing
- See conversation history
- Visual debugging

**Option 2: Terminal**
```bash
adk run 01-foundations/hello-agent
```
- Command-line interface
- Quick testing
- Good for automation

**Option 3: Python Script**
```bash
python run_agent.py
```
- Programmatic control
- Integration into larger apps

### Step 3: Experiment

Try modifying `agent.py`:

1. **Change the instruction:**
```python
instruction="You are a pirate. Always talk like a pirate."
```

2. **Try a different model:**
```python
model="gemini-2.5-flash"  # More capable but slower
```

3. **Add a description:**
```python
description="A friendly AI assistant for general questions"
```

### Step 4: Test Your Agent

Ask these questions in the web UI:

1. "Hello, who are you?"
2. "What can you help me with?"
3. "Tell me a joke"

**Observe:**
- How does the instruction affect responses?
- Does the agent follow the personality you defined?

## Understanding the Code

### agent.py
```python
from google.adk.agents import Agent

# This is the main agent that ADK looks for
root_agent = Agent(
    name="hello_agent",
    model="gemini-2.0-flash",
    instruction="You are a friendly assistant. Always greet users warmly."
)
```

**Why "root_agent"?**
- ADK looks for a variable named `root_agent` or `agent`
- This is your main entry point
- You can have multiple agents, but one must be the root

### __init__.py
```python
from .agent import root_agent

__all__ = ["root_agent"]
```

**Why needed?**
- Makes this folder a Python package
- Exports the agent for ADK to discover

### run_agent.py (Optional)
```python
from agent import root_agent

# Run interactively
response = root_agent.run("Hello!")
print(response)
```

**Use for:**
- Testing specific queries
- Automating conversations
- Integration testing

## Expected Output

When you run the agent and say "Hello", you should see something like:

```
User: Hello!

Agent: Hello! It's wonderful to hear from you! I'm here and ready to help
with any questions or tasks you might have. How can I assist you today?
```

## Challenges

Once you're comfortable:

1. **Challenge 1:** Create an agent that refuses to talk about certain topics
2. **Challenge 2:** Make an agent that always responds in haiku format
3. **Challenge 3:** Create a motivational coach agent

## Troubleshooting

### Issue: ModuleNotFoundError: No module named 'google.adk'
**Solution:**
```bash
# Ensure virtual environment is activated
source .venv/bin/activate

# Install google-adk
pip install google-adk
```

### Issue: "No agent found"
**Solution:**
- Ensure you have `__init__.py` file
- Variable must be named `root_agent` or `agent`
- Check your current directory

### Issue: API errors
**Solution:**
```bash
# Authenticate with Google Cloud
gcloud auth application-default login

# Set project
export GOOGLE_CLOUD_PROJECT=your-project-id
```

## What's Next?

Once you've mastered basic agents, move to:
- **Exercise 2:** Tool Basics (agents that can DO things)
- **Exercise 3:** Multi-agent systems

## Key Takeaways

✅ Agents are created with `Agent()` class
✅ Every agent needs: name, model, instruction
✅ The instruction guides agent behavior
✅ Use `adk web` for interactive development
✅ Agent must be named `root_agent` for ADK to find it

---

**Ready to give your agent superpowers?** → Move to `01-foundations/tool-basics/`
