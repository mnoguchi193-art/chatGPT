"""
Fibonacci — three approaches compared
--------------------------------------
1. Naive recursion      O(2^n) time, O(n) space
2. Memoized recursion   O(n) time,   O(n) space
3. Iterative            O(n) time,   O(1) space
"""

import functools
import time


def fib_naive(n: int) -> int:
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


@functools.lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


def fib_iter(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    n = 35
    for name, fn in [("naive", fib_naive), ("memoized", fib_memo), ("iterative", fib_iter)]:
        t0 = time.perf_counter()
        result = fn(n)
        elapsed = time.perf_counter() - t0
        print(f"fib({n}) = {result}  [{name}: {elapsed:.6f}s]")
