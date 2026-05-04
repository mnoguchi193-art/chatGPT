"""
Quick Sort
----------
Time:  O(n log n) average, O(n^2) worst (randomized pivot reduces risk)
Space: O(log n) stack
"""

import random


def _partition(arr: list, low: int, high: int) -> int:
    rand_idx = random.randint(low, high)
    arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def _quick_sort(arr: list, low: int, high: int) -> None:
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort(arr, low, pi - 1)
        _quick_sort(arr, pi + 1, high)


def quick_sort(arr: list) -> list:
    arr = arr[:]
    _quick_sort(arr, 0, len(arr) - 1)
    return arr


if __name__ == "__main__":
    data = [10, 7, 8, 9, 1, 5]
    print("Before:", data)
    print("After: ", quick_sort(data))
