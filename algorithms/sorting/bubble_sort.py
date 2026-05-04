"""
Bubble Sort
-----------
Time:  O(n^2) worst/average, O(n) best (with early exit)
Space: O(1)
"""


def bubble_sort(arr: list) -> list:
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Before:", data)
    print("After: ", bubble_sort(data))
