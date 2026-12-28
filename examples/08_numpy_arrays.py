"""NumPy arrays: replacing loops with vectorized operations.

Needs NumPy: python -m pip install numpy
"""

import numpy as np

products = ["Keyboard", "Mouse", "Monitor"]
prices = np.array([50, 20, 180])

# One row per product, one column per day
units = np.array([
    [3, 0, 5, 2],
    [8, 6, 0, 9],
    [1, 2, 1, 0],
])

print("Looping over an array gives you its rows:")
for product, row in zip(products, units, strict=True):
    print(f"  {product:<9}{row} total: {row.sum()}")

print("axis chooses the direction of the calculation:")
print(f"  Units per product (axis=1): {units.sum(axis=1)}")
print(f"  Units per day (axis=0):     {units.sum(axis=0)}")

print("Revenue per day, with loops and without them:")
revenue_with_loops = []
for day in range(units.shape[1]):
    total = 0
    for product_index in range(units.shape[0]):
        total += int(units[product_index, day] * prices[product_index])
    revenue_with_loops.append(total)
print(f"  Loops: {revenue_with_loops}")
print(f"  NumPy: {prices @ units}")  # @ multiplies matrices

print("A condition selects elements, with no if in a loop:")
print(f"  Zeros in the table: {np.count_nonzero(units == 0)}")
print(f"  Sales of 5 or more: {units[units >= 5]}")

print("np.where() chooses between two values:")
print(f"  {np.where(prices > 40, 'expensive', 'cheap')}")

print("Broadcasting repeats the smaller array for you:")
print(f"  With 10% off: {prices * 0.9}")
share = units / units.sum(axis=1, keepdims=True)
for product, row in zip(products, share, strict=True):
    print(f"  {product:<9}" + " ".join(f"{value:>4.0%}" for value in row))

print("When you do need the positions, use np.ndenumerate():")
for (row, day), sold in np.ndenumerate(units):
    if sold == 0:
        print(f"  No {products[row]} sold on day {day + 1}")
