# Exercise 6: Evaluation & Testing

Learn to systematically test and evaluate your agents for quality assurance.

## Learning Objectives

- Understand test files vs evalsets
- Create unit tests for agents (.test.json)
- Build integration tests for workflows (.evalset.json)
- Master evaluation metrics (Tool Trajectory, Response Match)
- Write pytest tests for automation
- Integrate evaluations into CI/CD pipelines
- Debug failed evaluations effectively

## What is Agent Evaluation?

Agent evaluation validates that your agent:
- Calls the **correct tools** in the right sequence
- Produces **accurate responses** that match expectations
- Handles **multi-turn conversations** properly
- Maintains **quality** over time

## Key Concepts

### 1. Test Files (.test.json) - Unit Testing

For **simple, single-turn** interactions:

```json
{
  "app_name": "weather_agent",
  "user_id": "test_user",
  "turns": [
    {
      "user_content": "What's the weather in London?",
      "expected_tool_use": [
        {
          "name": "get_weather",
          "args": {"location": "London"}
        }
      ],
      "reference": "The weather in London is cloudy, 15°C"
    }
  ]
}
```

**Use for:**
- Quick validation of basic capabilities
- Testing individual tools
- Regression testing

### 2. Evalsets (.evalset.json) - Integration Testing

For **complex, multi-turn** conversations:

```json
{
  "evals": [
    {
      "name": "booking_flow",
      "initial_state": {
        "user:preferred_airline": "Delta"
      },
      "turns": [
        {
          "user_content": "Book a flight to Paris",
          "expected_tool_use": [{"name": "search_flights"}],
          "reference": "I found flights to Paris..."
        },
        {
          "user_content": "Book the morning flight",
          "expected_tool_use": [{"name": "book_flight"}],
          "reference": "Your flight is booked..."
        }
      ]
    }
  ]
}
```

**Use for:**
- Multi-turn workflows
- State-dependent behaviors
- Complex user journeys

### 3. Evaluation Metrics

**Tool Trajectory Average Score**
- Compares actual vs expected tool calls
- Each matching tool call = 1.0, mismatch = 0.0
- Average across all calls
- Default threshold: **1.0 (100% match)**

**Response Match Score**
- Semantic similarity between actual and expected response
- Uses ROUGE-1 metric
- Accounts for variations in wording
- Default threshold: **0.8 (80% similarity)**

### 4. Configuration (test_config.json)

```json
{
  "criteria": {
    "tool_trajectory_avg_score": 1.0,
    "response_match_score": 0.8
  }
}
```

Adjust thresholds based on your needs.

## Running Evaluations

### Method 1: CLI

```bash
# Run single test file
adk eval 02-intermediate/evaluation tests/simple.test.json

# Run all evalsets
adk eval 02-intermediate/evaluation tests/*.evalset.json

# Run specific evals from evalset
adk eval 02-intermediate/evaluation tests/suite.evalset.json:eval1,eval2
```

### Method 2: Web UI

```bash
# Start web UI
adk web

# 1. Chat with agent and test behavior
# 2. Go to "Eval" tab
# 3. Click "Save as Evalset"
# 4. Run evaluation directly in UI
```

### Method 3: Pytest (Automation)

```python
import pytest
from google.adk.evaluation.agent_evaluator import AgentEvaluator

@pytest.mark.asyncio
async def test_weather_agent():
    await AgentEvaluator.evaluate(
        agent_module="evaluation",  # agent folder name
        eval_dataset_file_path_or_dir="tests/weather.test.json"
    )
```

Run with:
```bash
pytest tests/test_agent.py -v
```

## Exercise Files

### File 1: `agent.py` - Weather Agent to Test

Simple weather agent with intentional test points:
- get_weather tool
- get_forecast tool
- Clear expected behaviors

### File 2: `tests/simple.test.json` - Unit Test

Single-turn test for basic functionality.

### File 3: `tests/multi_turn.evalset.json` - Integration Test

Multi-turn conversation testing workflow.

### File 4: `tests/test_agent.py` - Pytest Suite

Automated testing with pytest.

### File 5: `tests/test_config.json` - Custom Criteria

Adjusted thresholds for specific needs.

## Test File Examples

### Example 1: Simple Tool Call Test

```json
{
  "app_name": "calculator",
  "user_id": "test",
  "turns": [
    {
      "user_content": "What is 5 + 3?",
      "expected_tool_use": [
        {
          "name": "add",
          "args": {"a": 5, "b": 3}
        }
      ],
      "reference": "The sum of 5 and 3 is 8"
    }
  ]
}
```

### Example 2: Multiple Tools

```json
{
  "app_name": "travel",
  "user_id": "test",
  "turns": [
    {
      "user_content": "Find flights and hotels in Tokyo",
      "expected_tool_use": [
        {"name": "search_flights", "args": {"destination": "Tokyo"}},
        {"name": "search_hotels", "args": {"destination": "Tokyo"}}
      ],
      "reference": "I found flights and hotels in Tokyo..."
    }
  ]
}
```

### Example 3: Multi-Turn Evalset

```json
{
  "evals": [
    {
      "name": "weather_conversation",
      "turns": [
        {
          "user_content": "What's the weather in Paris?",
          "expected_tool_use": [{"name": "get_weather"}],
          "reference": "The weather in Paris is..."
        },
        {
          "user_content": "How about tomorrow?",
          "expected_tool_use": [{"name": "get_forecast"}],
          "reference": "Tomorrow in Paris will be..."
        }
      ]
    }
  ]
}
```

## Pytest Testing

### Basic Test

```python
import pytest
from google.adk.evaluation.agent_evaluator import AgentEvaluator

@pytest.mark.asyncio
async def test_basic_weather():
    """Test basic weather query."""
    await AgentEvaluator.evaluate(
        agent_module="evaluation",
        eval_dataset_file_path_or_dir="tests/simple.test.json"
    )
```

### Test Directory

```python
@pytest.mark.asyncio
async def test_all_scenarios():
    """Run all test files in directory."""
    await AgentEvaluator.evaluate(
        agent_module="evaluation",
        eval_dataset_file_path_or_dir="tests/"
    )
```

### Specific Evalset Cases

```python
@pytest.mark.asyncio
async def test_specific_evals():
    """Run specific eval cases."""
    await AgentEvaluator.evaluate(
        agent_module="evaluation",
        eval_dataset_file_path_or_dir="tests/suite.evalset.json:case1,case2"
    )
```

## Best Practices

### ✅ DO:

- Start with **simple .test.json** files during development
- Use **.evalset.json** for complex workflows
- **Save real conversations** from `adk web` as evalsets
- Set **realistic thresholds** in test_config.json
- **Automate** evaluations in CI/CD
- Test **edge cases** and error scenarios
- **Version** evalsets with your code
- Use **descriptive names** for eval cases

### ❌ DON'T:

- Set tool_trajectory_score < 1.0 without good reason
- Forget to test error cases
- Hard-code secrets in test files
- Run heavy evalsets on every commit
- Ignore evaluation failures
- Test only happy paths
- Mix test data with production data

## Common Patterns

### Pattern 1: Golden Path Testing

```json
{
  "evals": [
    {
      "name": "happy_path_booking",
      "turns": [
        {"user_content": "Book flight to NYC", ...},
        {"user_content": "Confirm booking", ...}
      ]
    }
  ]
}
```

### Pattern 2: Error Handling

```json
{
  "turns": [
    {
      "user_content": "Book flight to InvalidCity123",
      "expected_tool_use": [{"name": "search_flights"}],
      "reference": "I couldn't find flights to that destination"
    }
  ]
}
```

### Pattern 3: State-Dependent Behavior

```json
{
  "evals": [
    {
      "name": "personalized_response",
      "initial_state": {
        "user:name": "Alice",
        "user:preferred_class": "business"
      },
      "turns": [
        {
          "user_content": "Find flights",
          "reference": "Hi Alice! I'll search for business class flights..."
        }
      ]
    }
  ]
}
```

### Pattern 4: Multi-Agent Testing

```json
{
  "turns": [
    {
      "user_content": "I need travel help",
      "expected_intermediate_agent_responses": [
        {
          "agent_name": "TravelCoordinator",
          "content": "I'll connect you with our specialists..."
        }
      ]
    }
  ]
}
```

## Debugging Failed Evaluations

### Using Web UI

1. Launch `adk web`
2. Load the failing evalset
3. Go to **Events** tab
4. Inspect:
   - Which tools were called (vs expected)
   - Actual response (vs reference)
   - State changes
   - Agent transfers

### Using CLI with Debug Logging

```bash
adk eval evaluation tests/failing.evalset.json --log_level debug
```

### Analyzing Failures

**Tool Trajectory Mismatch:**
- Check if agent called wrong tool
- Verify tool names match exactly
- Check argument values

**Response Match Low Score:**
- Check if response is semantically similar
- Consider if reference is too strict
- Adjust threshold if appropriate

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Test Agents

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install google-adk pytest pytest-asyncio
          pip install -r requirements.txt

      - name: Run pytest evaluations
        run: |
          pytest 02-intermediate/evaluation/tests/ -v

      - name: Run CLI evaluations
        run: |
          adk eval 02-intermediate/evaluation tests/*.evalset.json
```

## Challenges

### Challenge 1: Build Comprehensive Test Suite

For the weather agent, create:
- 5 unit tests (.test.json files)
- 2 multi-turn evalsets (.evalset.json files)
- Test both success and error cases
- Test with different cities and conditions

### Challenge 2: Implement pytest Automation

Create `test_suite.py` that:
- Tests all .test.json files
- Tests all .evalset.json files
- Has separate tests for each scenario
- Runs in CI/CD pipeline

### Challenge 3: Save Real Conversations

1. Use `adk web` to chat with agent
2. Save successful conversations as evalsets
3. Use these as regression tests
4. Add them to your test suite

### Challenge 4: Adjust Thresholds

Create `test_config.json` that:
- Sets appropriate thresholds for your agent
- Allows minor response variations
- Maintains strict tool usage requirements
- Documents why thresholds are set

## Evaluation Workflow

```
1. Develop Agent
   ↓
2. Test Interactively (adk web)
   ↓
3. Save Good Conversations as Evalsets
   ↓
4. Write Pytest Tests
   ↓
5. Set Thresholds (test_config.json)
   ↓
6. Add to CI/CD
   ↓
7. Iterate on Failures
```

## Key Takeaways

✅ **.test.json** for simple, single-turn tests
✅ **.evalset.json** for complex, multi-turn workflows
✅ **Tool Trajectory** ensures correct tool usage
✅ **Response Match** ensures quality responses
✅ **pytest** enables automation and CI/CD
✅ **adk web** makes creating evalsets easy
✅ **test_config.json** customizes thresholds
✅ **Evaluate early and often** for quality

---

**Congratulations!** You've completed Week 2 (Intermediate). You now know:
- Multi-agent systems
- Session & memory management
- Evaluation & testing

**Next:** Ready for Week 3 (Advanced)? That's where we deploy to production!
