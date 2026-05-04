"""
Topological Sort
----------------
Time:  O(V + E)
Space: O(V)

Orders nodes of a Directed Acyclic Graph (DAG) so that for every
directed edge u → v, u appears before v in the ordering.
Raises ValueError if the graph contains a cycle.
"""

from collections import deque


def topological_sort(graph: dict) -> list:
    """
    Kahn's algorithm (BFS-based).
    graph: {node: [neighbor, ...]}  (all nodes must be keys, even sinks)
    """
    in_degree = {node: 0 for node in graph}
    for node in graph:
        for nb in graph[node]:
            in_degree[nb] = in_degree.get(nb, 0) + 1

    queue = deque(n for n, d in in_degree.items() if d == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nb in graph.get(node, []):
            in_degree[nb] -= 1
            if in_degree[nb] == 0:
                queue.append(nb)

    if len(order) != len(graph):
        raise ValueError("Graph contains a cycle — topological sort not possible")
    return order


if __name__ == "__main__":
    # Task dependency graph: key must be done before its neighbors
    tasks = {
        "design":   ["coding"],
        "coding":   ["testing", "docs"],
        "testing":  ["deploy"],
        "docs":     ["deploy"],
        "deploy":   [],
    }
    print("Order:", topological_sort(tasks))

    # Cycle detection demo
    cyclic = {"a": ["b"], "b": ["c"], "c": ["a"]}
    try:
        topological_sort(cyclic)
    except ValueError as e:
        print("Cycle detected:", e)
