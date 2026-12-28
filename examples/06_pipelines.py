"""From a messy CSV to a sales report, in small steps."""

import csv
import io
from collections import defaultdict
from heapq import nlargest
from itertools import groupby
from typing import NamedTuple

# Stands in for a real file opened with open("orders.csv", newline="")
orders_file = io.StringIO("""\
id,customer,month,total,status
1,Ana,2026-01,120.00,paid
2,Leo,2026-01,35.50,pending
3,Mia,2026-01,80.00,paid
4,Ana,2026-02,oops,paid
5,Ana,2026-02,60.00,paid
6,Bia,2026-02,210.00,paid
7,Mia,2026-02,15.25,refunded
""")


class Order(NamedTuple):
    id: int
    customer: str
    month: str
    total: float
    status: str


def parse_orders(rows, problems):
    """Turns rows into orders, and writes down the ones it can't read."""
    for row in rows:
        try:
            yield Order(
                id=int(row["id"]),
                customer=row["customer"],
                month=row["month"],
                total=float(row["total"]),
                status=row["status"],
            )
        except ValueError as error:
            problems.append(f"order {row['id']}: {error}")


def only_paid(orders):
    return (order for order in orders if order.status == "paid")


# Nothing is read until list() asks for the first order
problems = []
paid = list(only_paid(parse_orders(csv.DictReader(orders_file), problems)))

print(f"{len(paid)} paid orders")
print(f"Problems: {problems}")

print("Two biggest orders:")
for order in nlargest(2, paid, key=lambda order: order.total):
    print(f"  {order.customer}: ${order.total:.2f}")

print("Total by customer:")
total_by_customer = defaultdict(float)
for order in paid:
    total_by_customer[order.customer] += order.total

grand_total = sum(total_by_customer.values())
for customer, total in sorted(
    total_by_customer.items(), key=lambda pair: pair[1], reverse=True
):
    print(f"  {customer}: ${total:.2f} ({total / grand_total:.0%})")

print("Total by month:")


def by_month(order):
    return order.month


# groupby() only joins neighbors, so sort by the same key first
for month, orders in groupby(sorted(paid, key=by_month), key=by_month):
    month_orders = list(orders)
    month_total = sum(order.total for order in month_orders)
    print(f"  {month}: ${month_total:.2f} in {len(month_orders)} orders")
