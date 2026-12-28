"""Looping over strings, dictionaries, and sets."""

from collections import Counter, defaultdict

print("Reading settings from a text:")
text = """
# Server settings
host = localhost
port = 8080

debug = true
"""
settings = {}
for line in text.splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue  # Skips blank lines and comments
    key, _, value = line.partition("=")
    settings[key.strip()] = value.strip()
print(f"  {settings}")

print("Counting words, ignoring case and punctuation:")
quote = "The more you loop, the more you learn. Loop well!"
words = [word.strip(".,!?").lower() for word in quote.split()]
for word, times in Counter(words).most_common(3):
    print(f"  {word}: {times}")

print("Sorting a dictionary by value:")
stock = {"apples": 5, "pears": 0, "plums": 12, "figs": 7}
by_quantity = sorted(stock.items(), key=lambda pair: pair[1], reverse=True)
for fruit, quantity in by_quantity:
    print(f"  {fruit:<7}{'#' * quantity}")

print("Filtering a dictionary:")
available = {fruit: quantity for fruit, quantity in stock.items() if quantity > 0}
print(f"  {available}")

print("Merging the stock of two stores:")
downtown = Counter(apples=5, pears=2)
airport = Counter(apples=1, plums=4)
print(f"  {dict(downtown + airport)}")

print("Looping over nested dictionaries:")
grades = {
    "Ana": {"math": 9, "history": 7},
    "Leo": {"math": 6, "history": 8},
}
by_subject = defaultdict(list)
for student, subjects in grades.items():
    for subject, grade in subjects.items():
        by_subject[subject].append((student, grade))
for subject, results in by_subject.items():
    print(f"  {subject}: {results}")

print("Comparing two lists with sets:")
invited = {"Ana", "Leo", "Mia", "Bia"}
confirmed = {"Mia", "Ana", "Zoe"}
print(f"  Coming: {sorted(invited & confirmed)}")
print(f"  No answer yet: {sorted(invited - confirmed)}")
print(f"  Not invited: {sorted(confirmed - invited)}")

print("Removing duplicates:")
visits = ["home", "blog", "home", "about", "blog"]
print(f"  sorted(set(...)): {sorted(set(visits))}")
print(f"  dict.fromkeys(...) keeps the order: {list(dict.fromkeys(visits))}")

print("Changing a dictionary while looping over it:")
try:
    for fruit in stock:
        if stock[fruit] == 0:
            del stock[fruit]
except RuntimeError as error:
    print(f"  RuntimeError: {error}")
