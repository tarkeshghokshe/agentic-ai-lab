# tools.py

import datetime

def calculator(expression):
    try:
        result = eval(expression)
        return f"Result: {result}"
    except:
        return "Invalid calculation"


def get_weather(city):
    # Mock weather (no API needed)
    return f"Weather in {city}: Sunny, 25°C"


def summarize_text(text):
    # Simple summarizer (first 5 words)
    words = text.split()
    summary = " ".join(words[:5])
    return f"Summary: {summary}..."