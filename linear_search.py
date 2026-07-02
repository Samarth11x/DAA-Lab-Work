"""
Linear Search
Time Complexity: O(n)
Space Complexity: O(1)
"""


def linear_search(arr, key):
    for index, value in enumerate(arr):
        if value == key:
            return index
    return -1


if __name__ == "__main__":
    numbers = [10, 20, 30, 40, 50]
    key = 30
    result = linear_search(numbers, key)

    if result != -1:
        print("Element found at index", result)
    else:
        print("Element not found")
