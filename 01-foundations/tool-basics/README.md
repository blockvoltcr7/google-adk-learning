# Exercise 2: Tool Basics

Now let's give your agent superpowers! Tools allow agents to DO things beyond just chatting.

## Learning Objectives

- Understand what tools are
- Create custom function tools
- Write effective tool docstrings
- Debug tool execution
- Combine multiple tools

## What are Tools?

Tools are functions that agents can call to:
- Fetch data (weather, news, stock prices)
- Perform calculations
- Interact with APIs
- Execute code
- Access databases
- And much more!

**Key insight:** The agent decides WHEN to use tools based on:
1. Your tool's docstring (this is critical!)
2. The user's query
3. The agent's instruction

## Exercise Steps

### Step 1: Simple Calculator Tool

Look at `agent.py` - we've added a simple calculator:

```python
def add(a: float, b: float) -> float:
    """Add two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The sum of a and b
    """
    return a + b
```

**Why the detailed docstring?**
- The agent reads this to understand what the tool does
- Without it, the agent won't know when to use it!
- It's like the tool's instruction manual

### Step 2: Run and Test

```bash
# Launch web UI
adk web

# Navigate to tool-basics folder
# Try these queries:
```

Test queries:
1. "What is 15 + 27?"
2. "Add 100 and 200"
3. "Calculate the sum of 45.5 and 32.8"

**Observe:**
- In the web UI, you'll see when tools are called
- The agent automatically chooses the right tool
- The agent formats the result nicely

### Step 3: Add More Tools

Now look at the complete example with multiple tools:

```python
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b

def divide(a: float, b: float) -> dict:
    """Divide two numbers."""
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}
```

**Notice:**
- `multiply` returns a simple value
- `divide` returns a dict for better error handling

### Step 4: Advanced - Mock Weather Tool

Check out the weather tool example:

```python
def get_weather(city: str) -> dict:
    """Get current weather for a city.

    This tool provides weather information including temperature
    and conditions. Use this when users ask about weather.

    Args:
        city: Name of the city (e.g., "New York", "London")

    Returns:
        Dictionary with temperature and condition
    """
    # Mock data - in real app, call weather API
    weather_data = {
        "new york": {"temp": 72, "condition": "sunny"},
        "london": {"temp": 62, "condition": "cloudy"},
        "tokyo": {"temp": 75, "condition": "clear"}
    }

    city_lower = city.lower()
    if city_lower in weather_data:
        return {
            "status": "success",
            "city": city,
            "temperature": weather_data[city_lower]["temp"],
            "condition": weather_data[city_lower]["condition"]
        }
    else:
        return {
            "status": "error",
            "message": f"No weather data for {city}"
        }
```

**Best practices shown:**
- Comprehensive docstring explaining WHEN to use the tool
- Error handling (unknown cities)
- Structured return values
- Mock data for learning (replace with real API later)

## Running Different Examples

### Example 1: Calculator Agent
```bash
cd 01-foundations/tool-basics
python run_calculator.py
```

### Example 2: Weather Agent
```bash
python run_weather.py
```

### Example 3: Multi-tool Agent
```bash
python run_multi_tool.py
```

## Experiment Challenges

### Challenge 1: Add More Math Operations
Add these tools:
- `subtract(a, b)` - Subtract b from a
- `power(base, exponent)` - Calculate base^exponent
- `square_root(n)` - Calculate square root

### Challenge 2: Enhance Weather Tool
Add features:
- More cities
- Humidity data
- Forecast for tomorrow
- Temperature units (Celsius/Fahrenheit)

### Challenge 3: Create New Tools
Build these from scratch:
- `flip_coin()` - Returns "heads" or "tails"
- `roll_dice(sides)` - Roll a dice with specified sides
- `get_random_fact()` - Return an interesting fact

## Tool Design Best Practices

### ✅ DO: Write Comprehensive Docstrings
```python
def good_tool(param: str) -> dict:
    """Clear description of what this tool does.

    Explain when the agent should use this tool.
    Be specific about the use cases.

    Args:
        param: Clear description of parameter

    Returns:
        Clear description of return value
    """
```

### ❌ DON'T: Skip Docstrings
```python
def bad_tool(param):  # Agent won't understand this!
    return result
```

### ✅ DO: Return Structured Data
```python
def good_tool() -> dict:
    return {
        "status": "success",
        "data": result,
        "error": None
    }
```

### ✅ DO: Handle Errors Gracefully
```python
def safe_tool(input: str) -> dict:
    try:
        result = risky_operation(input)
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}
```

## Understanding Tool Execution

When you ask "What's 5 + 3?":

1. **Agent receives query** → "What's 5 + 3?"
2. **Agent reads tool docstrings** → Sees `add` tool can add numbers
3. **Agent decides to use tool** → Calls `add(5, 3)`
4. **Tool executes** → Returns `8`
5. **Agent formats response** → "The sum of 5 and 3 is 8"

You can see this in the web UI's tool execution panel!

## Common Issues

### Issue: Agent doesn't use the tool
**Solutions:**
- Check docstring is clear and detailed
- Make sure query matches tool's purpose
- Try more explicit queries

### Issue: Tool returns error
**Solutions:**
- Check tool implementation
- Add error handling
- Validate inputs

### Issue: Type errors
**Solutions:**
- Use type hints: `def tool(x: int) -> str:`
- Validate input types in tool
- Return consistent types

## Expected Outputs

### Calculator Query
```
User: What is 15 + 27?

Tool Called: add(a=15, b=27)
Tool Result: 42

Agent: The sum of 15 and 27 is 42.
```

### Weather Query
```
User: What's the weather in London?

Tool Called: get_weather(city="London")
Tool Result: {"status": "success", "city": "London", "temperature": 62, "condition": "cloudy"}

Agent: The current weather in London is cloudy with a temperature of 62°F.
```

## Files in This Exercise

- `agent.py` - Main agent with calculator tools
- `weather_agent.py` - Agent with weather tool
- `multi_tool_agent.py` - Agent with multiple different tools
- `run_calculator.py` - Run calculator demo
- `run_weather.py` - Run weather demo
- `run_multi_tool.py` - Run multi-tool demo

## Key Takeaways

✅ Tools are Python functions that agents can call
✅ Docstrings are CRITICAL - agents read them to understand tools
✅ Use type hints for clarity
✅ Return structured data (dicts) for complex results
✅ Handle errors gracefully
✅ Test tools in the web UI to see execution flow

---

**Next:** Move to `01-foundations/workflow-agents/` to learn orchestration!
