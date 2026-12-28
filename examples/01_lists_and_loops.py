"""Loops over a small product list: for, while, break, continue, and else."""

products = [
    {"name": "Keyboard", "price": 50, "stock": 12},
    {"name": "Mouse", "price": 20, "stock": 0},
    {"name": "Monitor", "price": 180, "stock": 3},
    {"name": "Webcam", "price": 35, "stock": 7},
]

print("Numbered list:")
for position, product in enumerate(products, start=1):
    print(f"  {position}. {product['name']:<10} ${product['price']:>4}")

print("Backwards:")
for product in reversed(products):
    print(f"  {product['name']}")

print("Several results from a single loop:")
units = 0
value = 0
most_expensive = products[0]
for product in products:
    units += product["stock"]
    value += product["price"] * product["stock"]
    if product["price"] > most_expensive["price"]:
        most_expensive = product
print(f"  {units} units, worth ${value}")
print(f"  Most expensive: {most_expensive['name']}")

print("continue skips a value, break ends the loop:")
readings = ["21.5", "n/a", "22.0", "", "19.5", "END", "99.9"]
valid = []
for text in readings:
    if text == "END":
        break  # Nothing after this mark counts
    try:
        reading = float(text)
    except ValueError:
        print(f"  Skipped {text!r}")
        continue
    valid.append(reading)
print(f"  Average of {valid}: {sum(valid) / len(valid)}")


def first_available(items, budget):
    """Shows how else covers the "not found" case of a search."""
    for item in items:
        if item["stock"] > 0 and item["price"] <= budget:
            result = item["name"]
            break
    else:  # Runs only when the loop never reached break
        result = "nothing available"
    return result


print("for/else:")
print(f"  With $40: {first_available(products, 40)}")
print(f"  With $25: {first_available(products, 25)}")


def find_seat(rows, wanted):
    """In nested loops, break leaves only one loop. return leaves both."""
    for row_number, row in enumerate(rows, start=1):
        for seat_number, seat in enumerate(row, start=1):
            if seat == wanted:
                return row_number, seat_number
    return None


print("Nested loops:")
theater = [
    ["taken", "taken", "taken"],
    ["taken", "free", "taken"],
    ["free", "free", "free"],
]
print(f"  First free seat (row, seat): {find_seat(theater, 'free')}")
print(f"  First broken seat: {find_seat(theater, 'broken')}")

print("while: how many years until $1000 doubles at 7% a year?")
balance = 1000
years = 0
while balance < 2000:
    balance *= 1.07
    years += 1
print(f"  {years} years, with ${balance:.2f}")

print("while: read every page")
pages = {
    1: {"items": ["a", "b"], "next": 2},
    2: {"items": ["c"], "next": 3},
    3: {"items": ["d", "e"], "next": None},
}
all_items = []
page_number = 1
while page_number is not None:
    page = pages[page_number]
    all_items.extend(page["items"])
    page_number = page["next"]  # Without this line, the loop never ends
print(f"  {all_items}")

print("Reassigning the loop variable doesn't change the list:")
prices = [10, 20]
for price in prices:
    price = price * 2
print(f"  {prices}")

print("Changing the object it points to does:")
for product in products:
    if product["stock"] == 0:
        product["stock"] = 10  # A new delivery arrived
print(f"  Units of Mouse in stock: {products[1]['stock']}")
