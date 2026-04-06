# agent.py

from tools import calculator, get_weather, summarize_text
from logger import log_interaction


# Simulated LLM decision function
def decide_tool(user_input):

    user_input = user_input.lower()

    # This simulates LLM reasoning
    if "calculate" in user_input or any(op in user_input for op in "+-*/"):
        return "calculator"

    elif "weather" in user_input:
        return "weather"

    elif "summarize" in user_input or len(user_input.split()) > 5:
        return "summarizer"

    else:
        return "unknown"


# Execute tool
def execute_tool(tool, user_input):

    if tool == "calculator":
        expression = user_input.replace("calculate", "")
        return calculator(expression)

    elif tool == "weather":
        city = user_input.split()[-1]
        return get_weather(city)

    elif tool == "summarizer":
        text = user_input.replace("summarize", "")
        return summarize_text(text)

    else:
        return "No suitable tool found."


# Main loop
def main():
    while True:
        user_input = input("Enter command: ")

        if user_input == "exit":
            break

        tool = decide_tool(user_input)
        output = execute_tool(tool, user_input)

        print("Tool Used:", tool)
        print("Output:", output)

        log_interaction(user_input, tool, output)


if __name__ == "__main__":
    main()