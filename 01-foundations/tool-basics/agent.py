"""
Exercise 2: Tool Basics
Learn how to give agents capabilities with tools.
"""

from google.adk.agents import Agent


# Define tools as Python functions
def add(a: float, b: float) -> float:
    """Add two numbers together.

    Use this tool when the user wants to add or sum numbers.

    Args:
        a: The first number
        b: The second number

    Returns:
        The sum of a and b
    """
    return a + b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers together.

    Use this tool when the user wants to multiply numbers or
    calculate products.

    Args:
        a: The first number
        b: The second number

    Returns:
        The product of a and b
    """
    return a * b


def divide(a: float, b: float) -> dict:
    """Divide two numbers.

    Use this tool when the user wants to divide numbers or
    calculate quotients.

    Args:
        a: The numerator (number to be divided)
        b: The denominator (number to divide by)

    Returns:
        Dictionary with result or error message
    """
    if b == 0:
        return {
            "status": "error",
            "message": "Cannot divide by zero"
        }

    return {
        "status": "success",
        "result": a / b
    }


# Create agent with tools
root_agent = Agent(
    name="calculator_agent",
    model="gemini-2.0-flash",
    instruction="""You are a helpful calculator assistant.

Use the provided tools to help users with mathematical calculations.
Always show your work and explain the result clearly.""",
    tools=[add, multiply, divide]  # Pass tools here
)
