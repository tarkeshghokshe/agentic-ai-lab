# =============================================================================
# tools.py
# =============================================================================
# This file defines all the "tools" that our AI agent can use.
#
# What is a Tool?
#   In LangChain, a "tool" is just a Python function wrapped with a special
#   decorator (@tool). This decorator tells LangChain:
#     1. The function's NAME  → the LLM uses this to refer to the tool
#     2. The DOCSTRING        → the LLM reads this to understand WHEN to use it
#     3. The INPUT/OUTPUT     → what to pass in and what comes back
#
#   The LLM never calls tools directly. It says "I want to use tool X with
#   argument Y", and LangChain actually runs the function. The LLM just decides.
# =============================================================================

from langchain.tools import tool   # The decorator that turns a function into a LangChain tool
import datetime                    # Built-in Python module for date/time


# =============================================================================
# TOOL 1: Calculator
# =============================================================================
# This tool safely evaluates a math expression like "2 + 3 * 4"
#
# Why "safely"?
#   Python's built-in eval() can run ANY code, which is dangerous.
#   We restrict it to only math operations by passing a limited namespace.
# =============================================================================

@tool
def calculator(expression: str) -> str:
    """
    Useful for evaluating mathematical expressions.
    Input should be a valid math expression like '2 + 3' or '10 * 5 / 2'.
    Returns the computed result as a string.
    """
    try:
        # eval() computes a string as Python code
        # We pass {"__builtins__": {}} to block access to dangerous functions
        # and import math to allow things like sqrt, sin, etc.
        import math
        result = eval(expression, {"__builtins__": {}}, vars(math))
        return str(result)
    except Exception as e:
        return f"Error computing expression: {e}"


# =============================================================================
# TOOL 2: Weather (Mocked)
# =============================================================================
# A real weather tool would call an API like OpenWeatherMap.
# Here we "mock" it — we return fake but realistic data.
# This is standard practice when building/testing agents without API keys.
#
# The LLM doesn't know it's mocked — it just sees "weather tool returns data".
# =============================================================================

@tool
def get_weather(city: str) -> str:
    """
    Useful for getting the current weather of a city.
    Input should be a city name like 'Mumbai' or 'Delhi'.
    Returns temperature, condition, and humidity.
    """
    # Dictionary simulating a weather database
    mock_weather_data = {
        "mumbai":    {"temp": "32°C", "condition": "Humid and partly cloudy", "humidity": "78%"},
        "delhi":     {"temp": "38°C", "condition": "Hot and sunny",           "humidity": "40%"},
        "bangalore": {"temp": "24°C", "condition": "Pleasant with light wind", "humidity": "60%"},
        "chennai":   {"temp": "35°C", "condition": "Hot and humid",           "humidity": "75%"},
        "kolkata":   {"temp": "30°C", "condition": "Overcast",                "humidity": "70%"},
    }

    # Normalize input: lowercase + strip whitespace
    city_key = city.lower().strip()

    if city_key in mock_weather_data:
        data = mock_weather_data[city_key]
        return (
            f"Weather in {city.title()}:\n"
            f"  Temperature : {data['temp']}\n"
            f"  Condition   : {data['condition']}\n"
            f"  Humidity    : {data['humidity']}"
        )
    else:
        return f"Sorry, weather data for '{city}' is not available in our mock database."


# =============================================================================
# TOOL 3: Text Summarizer
# =============================================================================
# Summarizes a block of text by extracting the first few sentences.
#
# A real summarizer would use an NLP library (like sumy or transformers),
# but for this lab we keep it simple and library-free.
#
# The logic:
#   - Split text into sentences by ". "
#   - Take the first N sentences (default: 2)
#   - This gives a rough "extractive summary"
# =============================================================================

@tool
def summarize_text(text: str) -> str:
    """
    Useful for summarizing a long piece of text into a short version.
    Input should be a string of text that needs to be summarized.
    Returns a short summary of the key points.
    """
    # Split on period+space to get individual sentences
    sentences = text.split(". ")

    # If text is already short (≤ 2 sentences), return as-is
    if len(sentences) <= 2:
        return text.strip()

    # Take first 2 sentences and join them back
    summary = ". ".join(sentences[:2]).strip()

    # Make sure it ends with a period
    if not summary.endswith("."):
        summary += "."

    return f"Summary: {summary}"


# =============================================================================
# TOOL 4: Current Date & Time
# =============================================================================
# Returns the real current date and time.
# The LLM has no real-time awareness, so tools like this give it live data.
# =============================================================================

@tool
def get_current_datetime(query: str = "") -> str:
    """
    Useful for getting the current date and time.
    Use this when the user asks what time it is or what today's date is.
    Input can be any string (it is ignored); always returns current datetime.
    """
    now = datetime.datetime.now()
    return now.strftime("Current date: %A, %d %B %Y | Current time: %I:%M %p")


# =============================================================================
# Tool Registry
# =============================================================================
# We collect all tools into a single list.
# This list is passed to the agent in agent.py so it knows what's available.
# Adding a new tool is as simple as defining it above and adding it here.
# =============================================================================

all_tools = [calculator, get_weather, summarize_text, get_current_datetime]
