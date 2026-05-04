"""
Dijkstra's Shortest Path
------------------------
Time:  O((V + E) log V) with a min-heap
Space: O(V)

Finds shortest distances from a source node to all other nodes
in a weighted directed graph (non-negative weights only).
"""

import heapq


def dijkstra(graph: dict, source) -> tuple[dict, dict]:
    """
    graph: {node: [(neighbor, weight), ...]}
    Returns (dist, prev) — dist[node] = shortest distance,
    prev[node] = predecessor on the shortest path.
    """
    dist = {node: float("inf") for node in graph}
    dist[source] = 0
    prev = {node: None for node in graph}

    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale entry
        for v, weight in graph.get(u, []):
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))

    return dist, prev


def shortest_path(prev: dict, target) -> list:
    """Reconstruct the path to `target` using the predecessor map."""
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    return path[::-1]


if __name__ == "__main__":
    # Cities and travel times (minutes)
    graph = {
        "Tokyo":   [("Osaka", 150), ("Nagoya", 100)],
        "Nagoya":  [("Osaka", 60),  ("Tokyo", 100)],
        "Osaka":   [("Fukuoka", 90)],
        "Fukuoka": [],
    }
    dist, prev = dijkstra(graph, "Tokyo")
    for city, d in dist.items():
        path = shortest_path(prev, city)
        print(f"  {city}: {d} min  path={path}")
