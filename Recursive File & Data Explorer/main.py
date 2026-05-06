"""
Recursive Data Explorer
Author: Ali Al-Khazraji
"""

from explorer import *
from sample_data import *

def analyze_nested_numbers():
    print("\nDataset:", nested_numbers)

    print("Recursive Sum:", recursive_sum(nested_numbers))
    print("Total Values:", recursive_count(nested_numbers))
    print("Maximum Value:", recursive_max(nested_numbers))


def explore_categories():
    print("\n=== Category Explorer ===")
    display_nested_dictionary(nested_categories)


def main():
    while True:
        print("\n=== Recursive Data Explorer ===")
        print("1. Analyze nested numbers")
        print("2. Explore nested categories")
        print("0. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            analyze_nested_numbers()

        elif choice == "2":
            explore_categories()

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()