"""
BFS / DFS on an adjacency-list graph
-------------------------------------
BFS — level-by-level using a queue (shortest path)
DFS — depth-first using a stack or recursion
"""

from collections import deque


def bfs(graph: dict, start) -> list:
    visited, order = {start}, []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nb in graph.get(node, []):
            if nb not in visited:
                visited.add(nb)
                queue.append(nb)
    return order


def dfs_iterative(graph: dict, start) -> list:
    visited, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            for nb in reversed(graph.get(node, [])):
                if nb not in visited:
                    stack.append(nb)
    return order


def dfs_recursive(graph: dict, start, visited: set = None) -> list:
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]
    for nb in graph.get(start, []):
        if nb not in visited:
            order.extend(dfs_recursive(graph, nb, visited))
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("BFS:           ", bfs(graph, "A"))
    print("DFS iterative: ", dfs_iterative(graph, "A"))
    print("DFS recursive: ", dfs_recursive(graph, "A"))
