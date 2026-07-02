"""
Insertion Sort
Time Complexity: O(n^2)
Space Complexity: O(1)
"""


def insertion_sort(arr):
    nums = arr.copy()

    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1

        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1

        nums[j + 1] = key

    return nums


if __name__ == "__main__":
    numbers = [12, 11, 13, 5, 6]
    print("Sorted array:", insertion_sort(numbers))
