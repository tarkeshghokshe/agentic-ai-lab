# utils.py

def extract_numbers(text):
    numbers = []
    for word in text.split():
        if word.isdigit():
            numbers.append(int(word))
    return numbers


def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


def summarize_result(result):
    return f"The average is {result}, which represents the central value."