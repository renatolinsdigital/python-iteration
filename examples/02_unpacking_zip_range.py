"""Tuples, enumerate(), zip(), and range() working together."""

from itertools import zip_longest

students = ["Ana", "Leo", "Mia"]
math = [9, 6, 8]
history = [7, 8, 10]

print("Three lists in parallel, with a position:")
rows = zip(students, math, history, strict=True)
for position, (name, *grades) in enumerate(rows, start=1):
    average = sum(grades) / len(grades)
    print(f"  {position}. {name}: {grades}, average {average}")

print("zip(*rows) turns rows into columns:")
table = [
    ("Ana", 9, 7),
    ("Leo", 6, 8),
    ("Mia", 8, 10),
]
names, math_column, history_column = zip(*table)
print(f"  names: {names}")
print(f"  math: {math_column}, best grade: {max(math_column)}")

print("Lists of different lengths:")
tasks = ["design", "code", "test"]
people = ["Ana", "Leo"]
print(f"  zip() drops the rest: {list(zip(tasks, people))}")
print("  zip_longest() fills the gaps:")
for task, person in zip_longest(tasks, people, fillvalue="nobody yet"):
    print(f"    {task}: {person}")
try:
    list(zip(tasks, people, strict=True))
except ValueError as error:
    print(f"  strict=True complains: {error}")

print("Unpacking nested data:")
trips = [
    ("Recife", (-8.05, -34.9), ["beach", "music"]),
    ("Oslo", (59.91, 10.75), ["museums", "fjords", "skiing"]),
]
for city, (latitude, _), (first_activity, *others) in trips:
    hemisphere = "north" if latitude > 0 else "south"
    print(f"  {city} ({hemisphere}): {first_activity} and {len(others)} more")

print("range() with a step, to split a list into batches:")
emails = [f"user{number}@example.com" for number in range(1, 8)]
batch_size = 3
for start in range(0, len(emails), batch_size):
    batch = emails[start:start + batch_size]
    print(f"  Emails {start + 1} to {start + len(batch)}: {len(batch)} to send")

print("range() backwards:")
print(f"  {', '.join(str(number) for number in range(3, 0, -1))}, go!")

print("Multiplication table, with nested ranges:")
for row in range(1, 4):
    print("  " + " ".join(f"{row * column:>3}" for column in range(1, 6)))

print("Comparing two versions of a text, line by line:")
before = ["title", "first draft", "the end"]
after = ["title", "final draft", "the end"]
for line_number, (old, new) in enumerate(zip(before, after, strict=True), start=1):
    if old != new:
        print(f"  Line {line_number}: {old!r} became {new!r}")
