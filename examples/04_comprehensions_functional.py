"""Comprehensions, map(), filter(), reduce(), and sorting."""

from functools import reduce
from operator import itemgetter

employees = [
    {"id": 7, "name": "Ana", "team": "web", "salary": 5200, "skills": ["css", "js"]},
    {"id": 3, "name": "Leo", "team": "data", "salary": 6100, "skills": ["sql", "r"]},
    {"id": 9, "name": "Mia", "team": "web", "salary": 4800, "skills": ["js", "python"]},
    {"id": 4, "name": "Bia", "team": "data", "salary": 6100, "skills": []},
]

print("Filtering and transforming:")
print("  web team:", [e["name"] for e in employees if e["team"] == "web"])
print("  levels:", ["senior" if e["salary"] > 6000 else "junior" for e in employees])

print("A dictionary to find people by id, without searching:")
by_id = {employee["id"]: employee for employee in employees}
print(f"  Number 9 is {by_id[9]['name']}")

print("Flattening nested lists, without duplicates:")
print(" ", sorted({skill for e in employees for skill in e["skills"]}))

print("Updating copies, so that the originals don't change:")
raised = [{**e, "salary": round(e["salary"] * 1.1)} for e in employees]
print(f"  Ana: {employees[0]['salary']} before, {raised[0]['salary']} after")

print("Rows into columns, with a nested comprehension:")
matrix = [[1, 2, 3], [4, 5, 6]]
print(" ", [[row[column] for row in matrix] for column in range(3)])

print("map() and filter(), with functions that already exist:")
answers = ["12", "", "7", "30"]
print("  numbers:", list(map(int, filter(None, answers))))

print("Questions about the whole list:")
print("  Anyone without skills?", any(not e["skills"] for e in employees))
print("  Everyone above 4000?", all(e["salary"] > 4000 for e in employees))
print("  Total:", sum(e["salary"] for e in employees))
print("  Lowest salary:", min(employees, key=itemgetter("salary"))["name"])

print("Sorting by salary, highest first, and then by name:")
for employee in sorted(employees, key=lambda e: (-e["salary"], e["name"])):
    print(f"  {employee['salary']} {employee['name']}")


def pipe(value, *steps):
    """Passes a value through several functions, from left to right."""
    return reduce(lambda result, step: step(result), steps, value)


def remove_extra_spaces(text):
    return " ".join(text.split())


print("reduce() can combine functions too:")
title = pipe("  python   ITERATION guide ", remove_extra_spaces, str.lower, str.title)
print(f"  {title}")
