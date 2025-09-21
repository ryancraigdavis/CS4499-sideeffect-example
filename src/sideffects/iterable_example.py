import random


def get_random_number():
    """Returns a random number between 1 and 100."""
    return random.randint(1, 100)


def process_multiple_numbers(count):
    """List of processed random numbers (doubled)"""
    results = []
    for i in range(count):
        num = get_random_number()
        results.append(num * 2)
    return results


def calculate_sum_of_randoms(count):
    """Sum of all random numbers"""
    total = 0
    for i in range(count):
        total += get_random_number()
    return total
