# agent.py

from utils import extract_numbers, calculate_average, summarize_result


def plan_steps(user_input):

    steps = []

    if "average" in user_input:
        steps.append("extract_numbers")
        steps.append("calculate_average")

    if "summarize" in user_input:
        steps.append("summarize")

    return steps


def execute_plan(steps, user_input):

    data = None

    for step in steps:

        if step == "extract_numbers":
            data = extract_numbers(user_input)
            print("Step 1 - Extracted Numbers:", data)

        elif step == "calculate_average":
            data = calculate_average(data)
            print("Step 2 - Average:", data)

        elif step == "summarize":
            data = summarize_result(data)
            print("Step 3 - Summary:", data)

    return data


def main():
    while True:
        user_input = input("Enter command: ")

        if user_input == "exit":
            break

        steps = plan_steps(user_input)

        print("Planned Steps:", steps)

        result = execute_plan(steps, user_input)

        print("Final Output:", result)


if __name__ == "__main__":
    main()