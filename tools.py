def get_weather(location: str):
    """
    Get the current weather for a specific location.

    Args:
        location: The name of the city/location.
    """
    # This is a mock implementation
    print(f"DEBUG: Calling get_weather for {location}")
    if "london" in location.lower():
        return {"location": location, "temperature": "15°C", "condition": "Cloudy"}
    elif "tokyo" in location.lower():
        return {"location": location, "temperature": "22°C", "condition": "Sunny"}
    else:
        return {"location": location, "temperature": "20°C", "condition": "Partly Cloudy"}

def calculator(operation: str, a: float, b: float):
    """
    Perform a basic mathematical operation.

    Args:
        operation: The operation to perform ('add', 'subtract', 'multiply', 'divide').
        a: The first number.
        b: The second number.
    """
    print(f"DEBUG: Calling calculator with {operation}({a}, {b})")
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Error: Unknown operation"

def get_current_time():
    """Returns the current local time."""
    from datetime import datetime
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")

# List of tools to be passed to the LLM
tools = [get_weather, calculator, get_current_time]
