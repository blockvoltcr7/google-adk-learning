"""
Pytest test suite for weather agent.
Run with: pytest tests/test_agent.py -v
"""

import pytest
from google.adk.evaluation.agent_evaluator import AgentEvaluator


@pytest.mark.asyncio
async def test_simple_weather_query():
    """Test basic weather query functionality."""
    await AgentEvaluator.evaluate(
        agent_module="evaluation",
        eval_dataset_file_path_or_dir="tests/simple.test.json"
    )


@pytest.mark.asyncio
async def test_multi_turn_conversation():
    """Test multi-turn weather conversation."""
    await AgentEvaluator.evaluate(
        agent_module="evaluation",
        eval_dataset_file_path_or_dir="tests/multi_turn.evalset.json"
    )


@pytest.mark.asyncio
async def test_all_scenarios():
    """Run all test files in directory."""
    await AgentEvaluator.evaluate(
        agent_module="evaluation",
        eval_dataset_file_path_or_dir="tests/"
    )
