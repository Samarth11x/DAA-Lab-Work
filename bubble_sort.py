"""
Bubble Sort
Time Complexity: O(n^2)
Space Complexity: O(1)
"""


def bubble_sort(arr):
    nums = arr.copy()
    n = len(nums)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break

    return nums


if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Sorted array:", bubble_sort(numbers))
