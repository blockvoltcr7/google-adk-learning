# Google ADK Best Practices

A curated guide of best practices for building production-ready agents.

## 1. Agent Design

### ✅ DO: Build Specialized Agents
```python
# Good: Each agent has clear responsibility
weather_agent = Agent(name="weather", tools=[get_weather])
news_agent = Agent(name="news", tools=[get_news])
calendar_agent = Agent(name="calendar", tools=[get_events])

coordinator = Agent(
    name="assistant",
    tools=[weather_agent, news_agent, calendar_agent]
)
```

### ❌ DON'T: Create Monolithic Agents
```python
# Bad: One agent trying to do everything
super_agent = Agent(
    name="do_everything",
    tools=[
        get_weather, get_news, get_events,
        send_email, book_flight, analyze_data,
        # ... 50 more tools
    ]
)
```

### ✅ DO: Use Clear Instructions
```python
agent = Agent(
    name="customer_service",
    instruction="""You are a customer service agent for an e-commerce platform.

Your responsibilities:
1. Answer product questions using the product_search tool
2. Check order status using the order_status tool
3. Escalate complex issues to human agents

Always be polite and helpful. If you cannot help, say so clearly.""",
    tools=[product_search, order_status, escalate]
)
```

### ❌ DON'T: Use Vague Instructions
```python
agent = Agent(
    name="agent",
    instruction="Help users",  # Too vague!
    tools=[...]
)
```

## 2. Tool Development

### ✅ DO: Write Comprehensive Docstrings
```python
def get_weather(city: str, units: str = "celsius") -> dict:
    """Get current weather information for a city.

    The agent uses this tool to fetch real-time weather data.
    This should be used when users ask about weather conditions,
    temperature, or forecasts.

    Args:
        city: The name of the city (e.g., "New York", "London")
        units: Temperature units, either "celsius" or "fahrenheit"

    Returns:
        A dictionary with:
        - temperature: Current temperature as float
        - condition: Weather condition as string (e.g., "sunny", "rainy")
        - humidity: Humidity percentage as int
        - error: Error message if request fails (optional)

    Example:
        >>> get_weather("New York", "fahrenheit")
        {"temperature": 72.5, "condition": "sunny", "humidity": 65}
    """
    # Implementation
```

### ❌ DON'T: Skip Docstrings
```python
def get_weather(city, units="c"):  # Agent won't understand when to use this!
    # No docstring = agent confused
    return {...}
```

### ✅ DO: Return Structured Data
```python
from pydantic import BaseModel

class WeatherResponse(BaseModel):
    temperature: float
    condition: str
    humidity: int
    error: str | None = None

def get_weather(city: str) -> WeatherResponse:
    """Get weather for a city."""
    return WeatherResponse(
        temperature=25.0,
        condition="sunny",
        humidity=60
    )
```

### ✅ DO: Handle Errors Gracefully
```python
def get_weather(city: str) -> dict:
    """Get weather information."""
    try:
        response = weather_api.get(city)
        return {
            "status": "success",
            "data": response.data
        }
    except APIError as e:
        return {
            "status": "error",
            "error_message": f"Failed to fetch weather: {str(e)}",
            "city": city
        }
```

### ❌ DON'T: Let Exceptions Bubble Up
```python
def get_weather(city: str) -> dict:
    response = weather_api.get(city)  # Could crash agent!
    return response.data
```

## 3. Orchestration Patterns

### ✅ DO: Choose the Right Pattern

**Sequential**: When steps depend on each other
```python
# Research → Write → Edit (each needs previous result)
workflow = SequentialAgent(
    agents=[research_agent, writer_agent, editor_agent]
)
```

**Parallel**: When tasks are independent
```python
# Check weather, news, and stocks simultaneously
parallel = ParallelAgent(
    agents=[weather_agent, news_agent, stocks_agent]
)
```

**Loop**: For iterative refinement
```python
# Keep improving until quality threshold met
refinement = LoopAgent(
    agent=improver_agent,
    termination_condition=lambda state: state.get("quality") > 0.9
)
```

**LLM-driven**: For dynamic routing
```python
# Let AI decide which specialist to use
coordinator = Agent(
    name="smart_router",
    instruction="Analyze the request and route to the right specialist",
    tools=[specialist1, specialist2, specialist3]
)
```

## 4. Session & State Management

### ✅ DO: Use State for Current Context
```python
def process_request(state: dict, query: str) -> dict:
    # Access current conversation context
    user_prefs = state.get("user_preferences", {})
    conversation_history = state.get("history", [])

    # Update state
    state["last_query"] = query
    state["query_count"] = state.get("query_count", 0) + 1

    return result
```

### ✅ DO: Use Memory for Long-term Knowledge
```python
from google.adk.memory import VertexAIMemoryBankService

# Store important information
memory.add("User prefers vegetarian options")
memory.add("User is allergic to peanuts")

# Retrieve when needed
preferences = memory.search("food preferences")
```

### ✅ DO: Use Right Service for Environment
```python
# Development
from google.adk.sessions import InMemorySessionService
session_service = InMemorySessionService()

# Production
from google.adk.sessions import VertexAiSessionService
session_service = VertexAiSessionService(
    project="my-project",
    location="us-central1"
)
```

### ❌ DON'T: Use In-Memory in Production
```python
# Bad for production: data lost on restart!
session_service = InMemorySessionService()
```

## 5. Testing & Evaluation

### ✅ DO: Write Tests Early
```python
# tests/test_weather_agent.py
def test_weather_query():
    """Test agent handles weather query correctly."""
    result = weather_agent.run("What's the weather in NYC?")

    # Verify tool was called
    assert "get_weather" in result.tool_calls

    # Verify response mentions city
    assert "New York" in result.response.lower()
```

### ✅ DO: Create Evaluation Sets
```json
// evals/weather_agent_eval.json
{
    "test_cases": [
        {
            "user_query": "What's the weather in London?",
            "expected_tools": ["get_weather"],
            "expected_response_contains": ["London", "temperature"]
        },
        {
            "user_query": "Will it rain in Paris tomorrow?",
            "expected_tools": ["get_weather", "get_forecast"],
            "expected_response_contains": ["Paris", "rain", "tomorrow"]
        }
    ]
}
```

### ✅ DO: Test Multi-turn Conversations
```json
{
    "conversation": [
        {
            "user": "What's the weather in Tokyo?",
            "expected_tools": ["get_weather"],
            "state_after": {"last_city": "Tokyo"}
        },
        {
            "user": "How about tomorrow?",
            "expected_tools": ["get_forecast"],
            "should_use_context": true
        }
    ]
}
```

### ✅ DO: Automate Evaluations
```bash
# Add to CI/CD pipeline
pytest tests/
adk eval agent_folder/
```

## 6. Deployment

### ✅ DO: Use Environment Variables
```python
import os
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    name="my_agent",
    model=os.getenv("DEFAULT_MODEL", "gemini-2.0-flash")
)
```

### ❌ DON'T: Hardcode Configuration
```python
# Bad: Hardcoded values
agent = Agent(
    name="my_agent",
    model="gemini-2.0-flash",  # What if you want to change this?
    api_key="sk-1234567890"    # NEVER hardcode API keys!
)
```

### ✅ DO: Use Different Configs per Environment
```python
# config.py
import os

class Config:
    ENV = os.getenv("ENVIRONMENT", "development")

    if ENV == "production":
        SESSION_SERVICE = VertexAiSessionService
        MODEL = "gemini-2.0-flash"
        LOG_LEVEL = "WARNING"
    else:
        SESSION_SERVICE = InMemorySessionService
        MODEL = "gemini-2.0-flash"
        LOG_LEVEL = "DEBUG"
```

### ✅ DO: Implement Health Checks
```python
# For Cloud Run / Kubernetes
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "agent": agent.name,
        "version": "1.0.0"
    }
```

## 7. Security

### ✅ DO: Validate Tool Inputs
```python
def execute_sql(query: str) -> dict:
    """Execute SQL query."""
    # Validate input
    if any(keyword in query.upper() for keyword in ["DROP", "DELETE", "UPDATE"]):
        return {
            "error": "Destructive SQL operations not allowed",
            "query": query
        }

    # Safe execution
    return db.execute_read_only(query)
```

### ✅ DO: Use Secret Manager
```python
from google.cloud import secretmanager

def get_api_key(secret_name: str) -> str:
    client = secretmanager.SecretManagerServiceClient()
    name = f"projects/{project_id}/secrets/{secret_name}/versions/latest"
    response = client.access_secret_version(request={"name": name})
    return response.payload.data.decode("UTF-8")

# Use in agent
api_key = get_api_key("openai-api-key")
```

### ❌ DON'T: Commit Secrets
```bash
# Add to .gitignore
.env
*.key
*.json  # Service account keys
secrets/
```

### ✅ DO: Implement Rate Limiting
```python
from functools import lru_cache
import time

@lru_cache(maxsize=100)
def rate_limited_api_call(query: str, timestamp: int) -> dict:
    """API call with 1-second granularity caching."""
    return external_api.call(query)

def safe_api_tool(query: str) -> dict:
    """Tool with rate limiting."""
    current_second = int(time.time())
    return rate_limited_api_call(query, current_second)
```

## 8. Performance Optimization

### ✅ DO: Use Appropriate Models
```python
# Fast and cheap for simple tasks
quick_agent = Agent(model="gemini-2.0-flash")

# More capable for complex tasks
advanced_agent = Agent(model="gemini-2.5-flash")
```

### ✅ DO: Parallelize Independent Tasks
```python
# Good: Parallel execution
parallel_agent = ParallelAgent(
    agents=[agent1, agent2, agent3]  # Run simultaneously
)

# Bad: Sequential when unnecessary
sequential_agent = SequentialAgent(
    agents=[agent1, agent2, agent3]  # Wait for each
)
```

### ✅ DO: Cache Expensive Operations
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def expensive_computation(data: str) -> dict:
    """Cached expensive operation."""
    # Complex processing
    return result
```

## 9. Error Handling & Monitoring

### ✅ DO: Implement Comprehensive Error Handling
```python
def robust_tool(input: str) -> dict:
    """Well-designed tool with error handling."""
    try:
        result = process(input)
        return {
            "status": "success",
            "data": result
        }
    except ValidationError as e:
        return {
            "status": "error",
            "error_type": "validation",
            "message": str(e)
        }
    except APIError as e:
        return {
            "status": "error",
            "error_type": "api",
            "message": str(e)
        }
    except Exception as e:
        # Log unexpected errors
        logger.error(f"Unexpected error: {e}")
        return {
            "status": "error",
            "error_type": "unknown",
            "message": "An unexpected error occurred"
        }
```

### ✅ DO: Add Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def my_tool(input: str) -> dict:
    logger.info(f"Tool called with input: {input}")

    result = process(input)

    logger.info(f"Tool completed successfully")
    return result
```

### ✅ DO: Monitor in Production
```python
from google.cloud import monitoring_v3

def log_metric(metric_name: str, value: float):
    """Log custom metric to Cloud Monitoring."""
    client = monitoring_v3.MetricServiceClient()
    # ... implementation
```

## 10. Code Organization

### ✅ DO: Use Modular Structure
```
my_agent_app/
├── __init__.py
├── agent.py                 # Main agent definition
├── tools/
│   ├── __init__.py
│   ├── weather.py
│   ├── news.py
│   └── calendar.py
├── agents/
│   ├── __init__.py
│   ├── weather_agent.py
│   └── news_agent.py
├── config/
│   ├── __init__.py
│   ├── development.py
│   └── production.py
├── tests/
│   ├── test_agent.py
│   └── test_tools.py
├── evals/
│   └── agent_evalset.json
└── .env
```

### ✅ DO: Separate Concerns
```python
# tools/weather.py
def get_weather(city: str) -> dict:
    """Weather tool implementation."""
    pass

# agents/weather_agent.py
from tools.weather import get_weather

weather_agent = Agent(
    name="weather",
    tools=[get_weather]
)

# agent.py (main coordinator)
from agents.weather_agent import weather_agent

root_agent = Agent(
    name="assistant",
    tools=[weather_agent]
)
```

## 11. Common Pitfalls to Avoid

| ❌ Pitfall | ✅ Solution |
|-----------|-----------|
| One monolithic agent | Build specialized agents |
| Missing tool docstrings | Always document tools thoroughly |
| Hardcoded config | Use environment variables |
| No error handling | Return error info, don't crash |
| In-memory storage in prod | Use Vertex AI services |
| No testing | Write tests from day one |
| Sequential when parallel works | Use ParallelAgent |
| Ignoring state management | Use state for context |
| Committing secrets | Use Secret Manager + .gitignore |
| Vague agent instructions | Be specific and clear |

## 12. Pre-deployment Checklist

Before deploying to production:

- [ ] All tools have comprehensive docstrings
- [ ] Error handling implemented for all tools
- [ ] Environment variables used (no hardcoded values)
- [ ] Secrets stored in Secret Manager
- [ ] Automated tests written and passing
- [ ] Evaluation sets created and validated
- [ ] Using production-ready session service
- [ ] Logging and monitoring configured
- [ ] Health check endpoint implemented
- [ ] Rate limiting in place for external APIs
- [ ] .gitignore includes .env and secrets
- [ ] Documentation written
- [ ] Budget alerts configured
- [ ] IAM roles properly scoped

---

## Quick Reference: Decision Tree

**Need to coordinate multiple tasks?**
- Independent tasks → `ParallelAgent`
- Sequential steps → `SequentialAgent`
- Iterative refinement → `LoopAgent`
- Dynamic routing → LLM Agent with agent tools

**Need to store data?**
- Current conversation → Use `state`
- Across sessions → Use `memory`
- Configuration → Use environment variables
- Secrets → Use Secret Manager

**Need to test?**
- Single turn → Test file
- Multi-turn → Evalset file
- Automated → pytest + CI/CD

**Ready to deploy?**
- Development → `adk run` or `adk web`
- Production → Vertex AI Agent Engine or Cloud Run

---

Remember: **Start simple, test early, deploy confidently!**
