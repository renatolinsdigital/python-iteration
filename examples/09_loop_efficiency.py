"""Compares common iteration patterns. Takes several seconds to run.

Your numbers will differ: look at the proportions, not the exact times.
"""

import tracemalloc
from collections import deque
from itertools import islice
from timeit import repeat

try:
    import numpy as np
except ImportError:
    np = None  # The NumPy rows are left out


def measure(function, runs=3):
    """Runs a function several times and returns the best time, in ms."""
    return min(repeat(function, number=1, repeat=runs)) * 1000


def print_table(title, headers, rows):
    print(f"\n{title}")
    for first, *others in [headers, *rows]:
        cells = (f"{cell:,.2f}" if isinstance(cell, float) else cell for cell in others)
        print(f"  {first:<24}" + "".join(f"{cell:>18}" for cell in cells))


numbers = list(range(1_000_000))


# 1. The same sum, with the loop in Python or in compiled code
def add_up(values):
    total = 0
    for value in values:
        total += value
    return total


sums = {
    "sum()": lambda: sum(numbers),
    "for over a list": lambda: add_up(numbers),
}
if np is not None:
    array = np.array(numbers)
    sums["array.sum()"] = lambda: array.sum()
    sums["for over an array"] = lambda: add_up(array)
    sums["for with np.nditer()"] = lambda: add_up(np.nditer(array))

print_table(
    "1. Adding up 1,000,000 numbers",
    ["technique", "ms"],
    [(name, measure(function)) for name, function in sums.items()],
)


# 2. Which loop is faster?
def double_with_append():
    result = []
    for number in numbers:
        result.append(number * 2)
    return result


def double_with_range():
    result = []
    for index in range(len(numbers)):
        result.append(numbers[index] * 2)
    return result


def double_with_enumerate():
    result = numbers.copy()
    for index, number in enumerate(numbers):
        result[index] = number * 2
    return result


def double_with_while():
    result = []
    index = 0
    while index < len(numbers):
        result.append(numbers[index] * 2)
        index += 1
    return result


loops = {
    "comprehension": lambda: [number * 2 for number in numbers],
    "for and append()": double_with_append,
    "for and range(len())": double_with_range,
    "map() and lambda": lambda: list(map(lambda number: number * 2, numbers)),
    "for and enumerate()": double_with_enumerate,
    "while and a counter": double_with_while,
}
if np is not None:
    loops["NumPy, array * 2"] = lambda: array * 2

print_table(
    "2. Doubling 1,000,000 numbers",
    ["technique", "ms"],
    [(name, measure(function)) for name, function in loops.items()],
)

# 3. The hidden loop: "in" searches a list from the start every time
rows = []
for size in (1_000, 5_000, 10_000):
    first = [f"user-{number}" for number in range(size)]
    second = [f"user-{number + size // 2}" for number in range(size)]

    def search_list():
        return [name for name in first if name in second]

    def search_set():
        lookup = set(second)
        return [name for name in first if name in lookup]

    assert search_list() == search_set()
    rows.append((size, measure(search_list), measure(search_set)))
print_table("3. Values in both lists (ms)", ["size", "list", "set"], rows)

# 4. Joining two lists of data: search for each match, or build an index
rows = []
for size in (500, 1_000, 2_000):
    customers = [{"id": number, "name": f"user-{number}"} for number in range(size)]
    orders = [{"customer_id": number} for number in reversed(range(size))]

    def join_by_searching():
        return [
            next(c["name"] for c in customers if c["id"] == order["customer_id"])
            for order in orders
        ]

    def join_with_index():
        names = {customer["id"]: customer["name"] for customer in customers}
        return [names[order["customer_id"]] for order in orders]

    assert join_by_searching() == join_with_index()
    rows.append((size, measure(join_by_searching), measure(join_with_index)))
print_table("4. Finding each order's customer (ms)", ["size", "search", "dict"], rows)

# 5. Taking elements from the front
rows = []
for size in (10_000, 50_000, 100_000):

    def empty_list():
        queue = list(range(size))
        while queue:
            queue.pop(0)

    def empty_deque():
        queue = deque(range(size))
        while queue:
            queue.popleft()

    rows.append((size, measure(empty_list), measure(empty_deque)))
print_table("5. Emptying a queue (ms)", ["size", "pop(0)", "deque.popleft()"], rows)


# 6. Memory: a list holds everything, a generator holds one value at a time
def peak_memory(function):
    """Returns the most memory used while the function runs, in KB."""
    tracemalloc.start()
    function()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024


print_table(
    "6. Memory to add up 100,000 squares",
    ["technique", "KB"],
    [
        ("sum([...])", peak_memory(lambda: sum([n * n for n in range(100_000)]))),
        ("sum(...)", peak_memory(lambda: sum(n * n for n in range(100_000)))),
    ],
)

# 7. Eager or lazy. Counts the calls, so the result is always the same.
calls = 0


def double(number):
    global calls
    calls += 1
    return number * 2


eager_result = [double(number) for number in numbers][:3]
eager_calls = calls

calls = 0
lazy_result = list(islice((double(number) for number in numbers), 3))
lazy_calls = calls

assert eager_result == lazy_result
print_table(
    "7. Calls needed to get the first 3 results",
    ["technique", "calls"],
    [("list, then a slice", eager_calls), ("generator and islice()", lazy_calls)],
)
