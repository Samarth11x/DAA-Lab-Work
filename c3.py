"""
DAA Algorithm Files Index

Each important algorithm is now in its own named file.

Python files:
1. linear_search.py
2. binary_search.py
3. bubble_sort.py
4. selection_sort.py
5. insertion_sort.py
6. merge_sort.py
7. quick_sort.py
8. breadth_first_search.py
9. depth_first_search.py
10. dijkstra.py
11. knapsack_01.py
12. fibonacci_dp.py

C/C++ files:
1. boyer_moore.cpp
2. horspool_algorithm.cpp
3. merge_sort_cpp.cpp
4. prims_algorithm.cpp
5. fake_coin.cpp
6. fifo_page_replacement.c
7. iteration_example.cpp
8. topological_sort.cpp

Run any file directly, for example:
python binary_search.py
python merge_sort.py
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
    "boyer_moore.cpp",
    "horspool_algorithm.cpp",
    "merge_sort_cpp.cpp",
    "prims_algorithm.cpp",
    "fake_coin.cpp",
    "fifo_page_replacement.c",
    "iteration_example.cpp",
    "topological_sort.cpp",
]


if __name__ == "__main__":
    print("DAA algorithms are now separated into these files:\n")
    for file_name in ALGORITHM_FILES:
        print("-", file_name)
