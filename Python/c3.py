"""
DAA Python Algorithm Files Index

Each important Python algorithm is now in its own named file inside this
folder.
"""


ALGORITHM_FILES = [
    "linear_search.py",
    "binary_search.py",
    "bubble_sort.py",
    "selection_sort.py",
    "insertion_sort.py",
    "merge_sort.py",
    "quick_sort.py",
    "breadth_first_search.py",
    "depth_first_search.py",
    "dijkstra.py",
    "knapsack_01.py",
    "fibonacci_dp.py",
]


if __name__ == "__main__":
    print("DAA Python algorithms are separated into these files:\n")
    for file_name in ALGORITHM_FILES:
        print("-", file_name)
