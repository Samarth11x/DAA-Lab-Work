"""
Selection Sort
Time Complexity: O(n^2)
Space Complexity: O(1)
"""


def selection_sort(arr):
    nums = arr.copy()
    n = len(nums)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j
        nums[i], nums[min_index] = nums[min_index], nums[i]

    return nums


if __name__ == "__main__":
    numbers = [64, 25, 12, 22, 11]
    print("Sorted array:", selection_sort(numbers))
