"""
0/1 Knapsack using Dynamic Programming
Time Complexity: O(n * capacity)
Space Complexity: O(n * capacity)
"""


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


if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 5

    print("Maximum value:", knapsack_01(weights, values, capacity))
