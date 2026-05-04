"""
Heap Sort
---------
Time:  O(n log n) always
Space: O(1)
"""


def _heapify(arr: list, n: int, root: int) -> None:
    largest = root
    left, right = 2 * root + 1, 2 * root + 2
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    if largest != root:
        arr[root], arr[largest] = arr[largest], arr[root]
        _heapify(arr, n, largest)


def heap_sort(arr: list) -> list:
    arr = arr[:]
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0)
    return arr


if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]
    print("Before:", data)
    print("After: ", heap_sort(data))
