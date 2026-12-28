"""Iterators, generators, and itertools."""

import tempfile
from itertools import accumulate, batched, count, islice, pairwise, takewhile
from pathlib import Path


class Playlist:
    """An iterable that can be looped over many times.

    Because __iter__ is a generator, each loop gets a new iterator.
    """

    def __init__(self, *songs):
        self.songs = songs

    def __iter__(self):
        for number, song in enumerate(self.songs, start=1):
            yield f"{number}. {song}"


print("A class that works with for, list(), and unpacking:")
playlist = Playlist("Intro", "Chorus", "Finale")
for song in playlist:
    print(f"  {song}")
print(f"  Second time: {list(playlist)}")
first, *_ = playlist
print(f"  First song: {first}")


def flatten(items):
    """Flattens lists inside lists, however deep they are."""
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)  # Hands out everything from the inner call
        else:
            yield item


print("yield from:")
print(f"  {list(flatten([1, [2, [3, 4]], [], [[5]]]))}")


def primes():
    """An endless sequence: the caller decides when to stop."""
    found = []
    for number in count(start=2):
        # A number is prime if no smaller prime, up to its square root, divides it
        candidates = takewhile(lambda prime: prime * prime <= number, found)
        if all(number % prime != 0 for prime in candidates):
            found.append(number)
            yield number


print("An endless generator, used safely:")
print(f"  First 8 primes: {list(islice(primes(), 8))}")
print(f"  First prime over 100: {next(p for p in primes() if p > 100)}")


def read_errors(path):
    """Reads one line at a time, so the size of the file doesn't matter."""
    with open(path, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            level, _, message = line.strip().partition(" ")
            if level == "ERROR":
                yield line_number, message


print("Reading a file lazily:")
with tempfile.TemporaryDirectory() as folder:
    log_path = Path(folder) / "app.log"
    log_path.write_text(
        "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n",
        encoding="utf-8",
    )
    for line_number, message in read_errors(log_path):
        print(f"  Line {line_number}: {message}")

print("itertools with a week of sales:")
sales = [10, 12, 9, 15, 20, 18, 25]
print(f"  Running total: {list(accumulate(sales))}")
print(f"  Best so far:   {list(accumulate(sales, max))}")
print(f"  Daily change:  {[after - before for before, after in pairwise(sales)]}")
print(f"  In groups:     {list(batched(sales, 3))}")

print("A generator only works once:")
squares = (number ** 2 for number in range(4))
print(f"  First sum: {sum(squares)}, second sum: {sum(squares)}")
