"""
Binary Search
-------------
Time:  O(log n)
Space: O(1) iterative / O(log n) recursive

Precondition: array must be sorted.
Returns index of target or -1 if not found.
"""


def binary_search(arr: list, target) -> int:
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(arr: list, target, low: int = 0, high: int = None) -> int:
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)


if __name__ == "__main__":
    data = [2, 3, 4, 10, 40, 55, 60, 75, 90]
    print("Iterative:", binary_search(data, 10))       # 3
    print("Recursive:", binary_search_recursive(data, 10))  # 3
    print("Missing:  ", binary_search(data, 99))       # -1
