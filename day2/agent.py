# agent.py

from tools import calculator, get_weather, summarize_text

def decide_and_execute(user_input):
    user_input = user_input.lower()

    # Calculator
    if "calculate" in user_input:
        expression = user_input.replace("calculate", "")
        return calculator(expression)

    # Weather
    elif "weather" in user_input:
        words = user_input.split()
        city = words[-1]   # last word as city
        return get_weather(city)

    # Summarizer
    elif "summarize" in user_input:
        text = user_input.replace("summarize", "")
        return summarize_text(text)

    else:
        return "I don't understand."


def main():
    while True:
        user_input = input("Enter command: ")
        if user_input == "exit":
            break

        result = decide_and_execute(user_input)
        print(result)


if __name__ == "__main__":
    main()