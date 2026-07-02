"""
Binary Search
Time Complexity: O(log n)
Space Complexity: O(1)

Note: The array must be sorted.
"""


def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        if arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1


if __name__ == "__main__":
    numbers = [10, 20, 30, 40, 50]
    key = 40
    result = binary_search(numbers, key)

    if result != -1:
        print("Element found at index", result)
    else:
        print("Element not found")
