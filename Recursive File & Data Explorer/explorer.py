"""
Recursive traversal and analysis tools
"""

def recursive_sum(data):
    total = 0

    for item in data:
        if isinstance(item, list):
            total += recursive_sum(item)
        else:
            total += item

    return total


def recursive_count(data):
    count = 0

    for item in data:
        if isinstance(item, list):
            count += recursive_count(item)
        else:
            count += 1

    return count


def recursive_max(data):
    maximum = None

    for item in data:
        if isinstance(item, list):
            value = recursive_max(item)
        else:
            value = item

        if maximum is None or value > maximum:
            maximum = value

    return maximum


def display_nested_dictionary(data, depth=0):
    for key, value in data.items():
        print("  " * depth + f"- {key}")

        if isinstance(value, dict):
            display_nested_dictionary(value, depth + 1)

        elif isinstance(value, list):
            for item in value:
                print("  " * (depth + 1) + f"* {item}")