"""
Design and Analysis of Algorithms - Important Examples

This file is organized by algorithm name so it is easy to revise, run, and
upload to GitHub as a clean lab/reference file.
"""

from collections import deque
from heapq import heappop, heappush


# ---------------------------------------------------------------------------
# 1. Linear Search
# Time Complexity: O(n)
# Space Complexity: O(1)
# ---------------------------------------------------------------------------
def linear_search(arr, key):
    for index, value in enumerate(arr):
        if value == key:
            return index
    return -1


# ---------------------------------------------------------------------------
# 2. Binary Search
# Time Complexity: O(log n)
# Space Complexity: O(1)
# Note: Array must be sorted.
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# 3. Bubble Sort
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# 4. Selection Sort
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# 5. Insertion Sort
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# 6. Merge Sort
# Time Complexity: O(n log n)
# Space Complexity: O(n)
# ---------------------------------------------------------------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ---------------------------------------------------------------------------
# 7. Quick Sort
# Average Time Complexity: O(n log n)
# Worst Time Complexity: O(n^2)
# Space Complexity: O(log n)
# ---------------------------------------------------------------------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


# ---------------------------------------------------------------------------
# 8. Breadth First Search
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------------------------------
def bfs(graph, start):
    visited = set()
    order = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            order.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return order


# ---------------------------------------------------------------------------
# 9. Depth First Search
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------------------------------
def dfs(graph, start, visited=None, order=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []

    visited.add(start)
    order.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, order)

    return order


# ---------------------------------------------------------------------------
# 10. Dijkstra's Shortest Path Algorithm
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V)
# ---------------------------------------------------------------------------
def dijkstra(graph, source):
    distances = {node: float("inf") for node in graph}
    distances[source] = 0
    priority_queue = [(0, source)]

    while priority_queue:
        current_distance, current_node = heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heappush(priority_queue, (distance, neighbor))

    return distances


# ---------------------------------------------------------------------------
# 11. 0/1 Knapsack Dynamic Programming
# Time Complexity: O(n * capacity)
# Space Complexity: O(n * capacity)
# ---------------------------------------------------------------------------
def knapsack_01(weights, values, capacity):
    n = len(values)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for current_capacity in range(1, capacity + 1):
            if weights[i - 1] <= current_capacity:
                include_item = values[i - 1] + dp[i - 1][current_capacity - weights[i - 1]]
                exclude_item = dp[i - 1][current_capacity]
                dp[i][current_capacity] = max(include_item, exclude_item)
            else:
                dp[i][current_capacity] = dp[i - 1][current_capacity]

    return dp[n][capacity]


# ---------------------------------------------------------------------------
# 12. Fibonacci Using Dynamic Programming
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------------------------------
def fibonacci_dp(n):
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def print_result(title, value):
    print(f"{title}: {value}")


def main():
    numbers = [64, 34, 25, 12, 22, 11, 90]
    sorted_numbers = [11, 12, 22, 25, 34, 64, 90]

    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }

    weighted_graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 5), ("D", 10)],
        "C": [("E", 3)],
        "D": [("F", 11)],
        "E": [("D", 4)],
        "F": [],
    }

    print("\n--- Searching Algorithms ---")
    print_result("Linear Search index of 25", linear_search(numbers, 25))
    print_result("Binary Search index of 34", binary_search(sorted_numbers, 34))

    print("\n--- Sorting Algorithms ---")
    print_result("Bubble Sort", bubble_sort(numbers))
    print_result("Selection Sort", selection_sort(numbers))
    print_result("Insertion Sort", insertion_sort(numbers))
    print_result("Merge Sort", merge_sort(numbers))
    print_result("Quick Sort", quick_sort(numbers))

    print("\n--- Graph Algorithms ---")
    print_result("BFS from A", bfs(graph, "A"))
    print_result("DFS from A", dfs(graph, "A"))
    print_result("Dijkstra from A", dijkstra(weighted_graph, "A"))

    print("\n--- Dynamic Programming Algorithms ---")
    print_result("0/1 Knapsack maximum value", knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 5))
    print_result("Fibonacci number at position 10", fibonacci_dp(10))


if __name__ == "__main__":
    main()
