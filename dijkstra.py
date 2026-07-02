"""
Dijkstra's Shortest Path Algorithm
Time Complexity: O((V + E) log V)
Space Complexity: O(V)
"""

from heapq import heappop, heappush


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


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 5), ("D", 10)],
        "C": [("E", 3)],
        "D": [("F", 11)],
        "E": [("D", 4)],
        "F": [],
    }

    print("Shortest distances from A:", dijkstra(graph, "A"))
