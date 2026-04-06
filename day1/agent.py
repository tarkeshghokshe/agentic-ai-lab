import datetime

def handle_input(user_input):
    user_input = user_input.lower()

    # Greeting
    if "hello" in user_input:
        return "Hello! How can I help you?"

    # Date
    elif "date" in user_input:
        return str(datetime.date.today())

    # Calculator
    elif "calculate" in user_input:
        try:
            expression = user_input.replace("calculate", "")
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Invalid calculation"

    else:
        return "I don't understand your request."


def main():
    while True:
        user_input = input("Enter command: ")
        if user_input == "exit":
            break
        response = handle_input(user_input)
        print(response)


if __name__ == "__main__":
    main()
