"""
0/1 Knapsack Problem
---------------------
Time:  O(n * capacity)
Space: O(capacity)  — 1-D rolling array

Given items with weights and values, maximize the total value
that fits within a weight capacity. Each item can be used at most once.
"""

from dataclasses import dataclass


@dataclass
class Item:
    name: str
    weight: int
    value: int


def knapsack(items: list[Item], capacity: int) -> tuple[int, list[str]]:
    """
    Returns (max_value, list_of_chosen_item_names).
    """
    n = len(items)
    # 2-D table for backtracking
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i, item in enumerate(items, 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if item.weight <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - item.weight] + item.value)

    # Backtrack to find chosen items
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(items[i - 1].name)
            w -= items[i - 1].weight

    return dp[n][capacity], chosen[::-1]


if __name__ == "__main__":
    items = [
        Item("laptop",     3, 4),
        Item("headphones", 1, 2),
        Item("camera",     2, 3),
        Item("book",       1, 1),
        Item("charger",    1, 2),
    ]
    capacity = 5
    max_val, selected = knapsack(items, capacity)
    print(f"Max value: {max_val}")
    print(f"Selected:  {selected}")
