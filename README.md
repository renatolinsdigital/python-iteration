# Python Iteration

*Essential notes by Renato Lins*

![Repository Banner](./banner/banner.png)

Iteration is a crucial topic for programming in Python. Lists, strings, dictionaries, files, and even simple counters are all handled with the same `for` loop, and Python gives you elegant tools to build on top of it: `enumerate()`, `zip()`, comprehensions, generators, and more. This guide explores the core iteration mechanisms in a straightforward yet thoughtful manner, including what makes a loop fast or slow.

## Table of Contents

**Part 1 - Looping Through Data**

1. [Intro to Iterables, Lists and Arrays](#1-intro-to-iterables-lists-and-arrays)
2. [Iterating Through Lists](#2-iterating-through-lists)
3. [Controlling the Loop: `break`, `continue`, and `else`](#3-controlling-the-loop-break-continue-and-else)
4. [Iterating Through Arrays](#4-iterating-through-arrays)
5. [Tuples and Unpacking](#5-tuples-and-unpacking)
6. [Understanding enumerate() Better](#6-understanding-enumerate-better)
7. [Looping in Parallel with zip()](#7-looping-in-parallel-with-zip)
8. [Understanding range() Better](#8-understanding-range-better)
9. [Iterating Through Dictionaries and Sets](#9-iterating-through-dictionaries-and-sets)
10. [Comparing Lists and Strings](#10-comparing-lists-and-strings)

**Part 2 - Building and Transforming**

11. [Understanding Comprehensions](#11-understanding-comprehensions)
12. [Iterators and Generators](#12-iterators-and-generators)
13. [Adopting a Functional Approach](#13-adopting-a-functional-approach)
14. [Useful Tools from itertools](#14-useful-tools-from-itertools)

**Part 3 - Writing Good Loops**

15. [Efficiency in Loops](#15-efficiency-in-loops)
16. [Common Mistakes](#16-common-mistakes)
17. [Choosing the Right Tool](#17-choosing-the-right-tool)

**Wrapping Up**

18. [Exercises and Answers](#18-exercises-and-answers)
19. [Running the Examples](#19-running-the-examples)
20. [Summary](#20-summary)

---

## 1. Intro to Iterables, Lists and Arrays

**Iterables** are objects that can hand out their elements one at a time, which means you can use them in a `for` loop. Lists, tuples, strings, dictionaries, sets, files, and generators are all iterables.

Some iterables are also **sequences**: they have a fixed order, a length, and positions, so they support indexing (`items[0]`) and slicing (`items[1:3]`). Lists, tuples, strings, and ranges are sequences. Sets, dictionaries, and generators are not.

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart TD
    accTitle: Families of iterables in Python
    accDescr: Iterables are divided into sequences, such as list, tuple, str, and range, collections without positions, such as dict and set, and iterators, such as generators and files, which can only be used once.
    A["Iterables<br/>work with for"] --> B["Sequences<br/>have positions"]
    A --> C["Collections<br/>no positions"]
    A --> D["Iterators<br/>used only once"]
    B --> B1["list, tuple,<br/>str, range"]
    C --> C1["dict, set"]
    D --> D1["generators,<br/>files, zip"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class B1,C1,D1 key
```

**Lists** are the most common sequence. A structure like `[1, 2, 3, 4]` is a list: it's built into Python, it can hold elements of different types, and it's **mutable**, meaning you can change it after creating it:

```python
my_list = [1, "two", 3.0]
my_list.append(4)   # Adds an element at the end
my_list[0] = 10     # Replaces an element

print(my_list)      # Output: [10, 'two', 3.0, 4]
print(my_list[-1])  # Output: 4
print(my_list[1:3]) # Output: ['two', 3.0]
```

**Arrays** store elements of a **single type** in a compact block of memory. Python has a basic `array` module, but in practice most people use the NumPy library, whose arrays are much faster than lists for numerical work:

```python
import numpy as np

my_array = np.array([1, 2, 3, 4])
print(my_array)       # Output: [1 2 3 4]
print(my_array.dtype) # Output: int64
```

Use lists by default, and NumPy arrays when you do math on a lot of numbers.

---

## 2. Iterating Through Lists

Iterating over a list means visiting its elements one by one. There are several ways to do it, and the first one covers most cases.

**Using a for loop:** the loop variable receives each element directly, with no counter to manage.

```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
# Output:
# apple
# banana
# cherry
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart TD
    accTitle: How a for loop works
    accDescr: The loop asks for the next element. While there is one, it is stored in the variable and the body runs. When there are no more elements, the loop ends.
    A(["for fruit in fruits"]) --> B{"Is there a<br/>next element?"}
    B -->|"yes"| C["Store it<br/>in fruit"]
    C --> D["Run the body"]
    D --> B
    B -->|"no"| E(["Loop ends"])
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class B key
```

**Using enumerate():** when you need the position and the value, `enumerate()` gives you both ([section 6](#6-understanding-enumerate-better) has the details).

```python
fruits = ["apple", "banana"]

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")
# Output:
# Index 0: apple
# Index 1: banana
```

**Using a list comprehension:** when the goal is to build a new list, a comprehension does it in one line ([section 11](#11-understanding-comprehensions)).

```python
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]

print(squares)  # Output: [1, 4, 9, 16, 25]
```

**Using range():** `range(len(...))` generates the positions, and you read each element by index. You'll see it often in code by people coming from other languages, but `enumerate()` is usually clearer. It's still useful when you need to replace elements in the same list:

```python
prices = [10, 20, 30]

for index in range(len(prices)):
    prices[index] = prices[index] * 2

print(prices)  # Output: [20, 40, 60]
```

**Using a while loop:** a `while` loop repeats as long as a condition is true. It isn't the natural choice for visiting a list. Use it when you don't know in advance how many rounds you need:

```python
# How many times can 100 be halved until it reaches 1?
number = 100
steps = 0

while number > 1:
    number = number // 2  # 50, 25, 12, 6, 3, 1
    steps += 1            # Without progress, the loop would never end

print(steps)  # Output: 6
```

**Checking if a value exists:** you don't need to write a loop for this. The `in` operator does the search for you:

```python
fruits = ["apple", "banana", "cherry"]

print("banana" in fruits)    # Output: True
print("grape" not in fruits) # Output: True
```

---

## 3. Controlling the Loop: `break`, `continue`, and `else`

`continue` skips the rest of the current round, and `break` ends the whole loop:

```python
readings = [4, -1, 7, 0, 9]

for reading in readings:
    if reading < 0:
        continue  # Invalid reading: skip it
    if reading == 0:
        break     # 0 means "end of data": stop
    print(reading)
# Output:
# 4
# 7
```

Python loops can also have an `else` block. It runs only if the loop finished **without** reaching a `break`. Think of it as "no break". It's handy for searches, because it covers the "not found" case:

```python
def find_user(users, name):
    for user in users:
        if user == name:
            print(f"Found {name}")
            break
    else:
        print(f"{name} is not on the list")


find_user(["Ana", "Leo"], "Leo")  # Output: Found Leo
find_user(["Ana", "Leo"], "Mia")  # Output: Mia is not on the list
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart TD
    accTitle: How for and else work together
    accDescr: While there are elements, the body runs. If the body reaches a break, the loop ends and else is skipped. If the elements run out, the else block runs.
    A{"Next element?"} -->|"yes"| B["Run the body"]
    B --> C{"break?"}
    C -->|"no"| A
    C -->|"yes"| D(["Skip else"])
    A -->|"no more"| E(["Run else"])
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class D,E key
```

---

## 4. Iterating Through Arrays

NumPy arrays work with the same `for` loop as lists. With a two-dimensional array, the loop gives you one **row** at a time:

```python
import numpy as np

grid = np.array([[1, 2], [3, 4]])

for row in grid:
    print(row)
# Output:
# [1 2]
# [3 4]

# .flat visits every element, whatever the number of dimensions
for element in grid.flat:
    print(element)
# Output:
# 1
# 2
# 3
# 4
```

**But the point of NumPy is not to loop at all.** Its operations are **vectorized**: you write them for the whole array, and the loop runs inside NumPy in compiled code, which is far faster than a Python loop:

```python
import numpy as np

prices = np.array([10, 20, 30, 40])

print(prices * 2)          # Output: [20 40 60 80]
print(prices.sum())        # Output: 100
print(prices[prices > 15]) # Output: [20 30 40]
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: Python loop compared with a vectorized operation
    accDescr: In a Python loop, Python handles every element one at a time. In a vectorized operation, Python makes a single call and NumPy processes the whole array in compiled code.
    subgraph LOOP["Python loop"]
        direction TB
        A1["Take one<br/>element"] --> A2["Python<br/>multiplies it"]
        A2 --> A3{"More?"}
        A3 -->|"yes"| A1
        A3 -->|"no"| A4(["Done"])
    end
    subgraph VECTOR["prices * 2"]
        direction TB
        B1["One call<br/>from Python"] --> B2["Compiled loop<br/>inside NumPy"]
        B2 --> B3(["Done"])
    end
    LOOP ~~~ VECTOR
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class A2,B2 key
```

Adding up one million numbers shows the difference:

| Technique | Time |
|---|---|
| `array.sum()` (vectorized) | 0.2 ms |
| `for` loop over a list | 28 ms |
| `for` loop over a NumPy array | 63 ms |
| `for` loop with `np.nditer()` | 872 ms |

Notice that looping over a NumPy array in Python is **slower** than looping over a list, because each element has to be converted into a Python object. You may also find `np.nditer()` recommended as an efficient way to loop. It's meant for advanced cases, such as controlling the order in which several arrays are visited, and it's the slowest option for a simple loop.

---

## 5. Tuples and Unpacking

Tuples are sequences like lists, with one key difference: they're **immutable**, so they can't be changed after they're created. They're a good way to keep related values together:

```python
product = ("apple", 1.5, True)

print(product[0])    # Output: apple
print(len(product))  # Output: 3

# product[0] = "pear"
# TypeError: 'tuple' object does not support item assignment
```

What creates a tuple is the comma, not the parentheses. That's why a tuple with a single element needs a trailing comma: `("apple",)` is a tuple, and `("apple")` is just a string.

**Unpacking** assigns each element to its own variable. It's what makes loops over pairs so readable:

```python
name, price, in_stock = ("apple", 1.5, True)
print(name, price)  # Output: apple 1.5

people = [("Ana", 30), ("Leo", 25)]

for name, age in people:
    print(f"{name} is {age} years old")
# Output:
# Ana is 30 years old
# Leo is 25 years old
```

Use `*` to collect the remaining elements into a list, and `_` for the values you don't need:

```python
first, *others = [1, 2, 3, 4]
print(first, others)  # Output: 1 [2, 3, 4]

name, _, city = ("Ana", 30, "Recife")
print(name, city)     # Output: Ana Recife
```

Tuples matter for iteration because `enumerate()`, `zip()`, and `dict.items()`, which come next, all hand out tuples.

---

## 6. Understanding enumerate() Better

`enumerate()` tracks the position while you loop. It doesn't create a list. It returns an **iterator** that produces `(index, value)` tuples as you ask for them:

```python
fruits = ["apple", "banana", "cherry"]

print(list(enumerate(fruits)))
# Output: [(0, 'apple'), (1, 'banana'), (2, 'cherry')]

for index, fruit in enumerate(fruits):
    print(index, fruit)
# Output:
# 0 apple
# 1 banana
# 2 cherry
```

The syntax is `enumerate(iterable, start=0)`. Change `start` when counting from 0 isn't what people expect, as in a numbered list:

```python
fruits = ["apple", "banana", "cherry"]

for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")
# Output:
# 1. apple
# 2. banana
# 3. cherry
```

Note that `start` only changes the number. The loop still begins with the first element.

---

## 7. Looping in Parallel with zip()

`zip()` walks through two or more iterables at the same time and groups their elements into tuples:

```python
names = ["Ana", "Leo", "Mia"]
scores = [9, 7, 8]

for name, score in zip(names, scores):
    print(f"{name}: {score}")
# Output:
# Ana: 9
# Leo: 7
# Mia: 8

# It's also the easiest way to build a dictionary from two lists
print(dict(zip(names, scores)))  # Output: {'Ana': 9, 'Leo': 7, 'Mia': 8}
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: How zip pairs elements
    accDescr: The names Ana, Leo, Mia and the scores 9, 7, 8 go into zip, which produces the pairs Ana 9, Leo 7, and Mia 8.
    A["names<br/>Ana, Leo, Mia"] --> C["zip()"]
    B["scores<br/>9, 7, 8"] --> C
    C --> D["(Ana, 9)"]
    C --> E["(Leo, 7)"]
    C --> F["(Mia, 8)"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class D,E,F key
```

> [!WARNING]
> `zip()` stops at the **shortest** iterable and silently drops the rest. If the lists should always have the same length, pass `strict=True` to get an error when they don't.

```python
print(list(zip([1, 2, 3], ["a", "b"])))  # Output: [(1, 'a'), (2, 'b')]

try:
    list(zip([1, 2, 3], ["a", "b"], strict=True))
except ValueError as error:
    print(error)  # Output: zip() argument 2 is shorter than argument 1
```

---

## 8. Understanding range() Better

`range()` represents a sequence of numbers. The general form is `range(start, stop, step)`:

* `start` (optional): the first number. The default is 0.
* `stop`: where to stop. This number is **not included**.
* `step` (optional): the distance between numbers. The default is 1, and it can be negative.

```python
print(list(range(5)))         # Output: [0, 1, 2, 3, 4]
print(list(range(1, 6)))      # Output: [1, 2, 3, 4, 5]
print(list(range(0, 16, 3)))  # Output: [0, 3, 6, 9, 12, 15]
print(list(range(5, 0, -1)))  # Output: [5, 4, 3, 2, 1]
```

In a loop, use the range directly. There's no need to turn it into a list first:

```python
total = 0
for number in range(1, 101):
    total += number

print(total)  # Output: 5050
```

**Why ranges are efficient:** a range doesn't store its numbers. It only remembers `start`, `stop`, and `step`, and calculates each number when it's needed. That's why a range of a million numbers takes up as little memory as a range of ten:

```python
import sys

numbers = range(1_000_000)

print(sys.getsizeof(numbers))              # Output: 48
print(sys.getsizeof(list(numbers)) > 8_000_000)  # Output: True

# It still behaves like a sequence
print(numbers[500])        # Output: 500
print(999_999 in numbers)  # Output: True
```

The range uses 48 bytes, and the list more than 8 million. The `in` check is fast too, because Python calculates the answer instead of searching.

Create a list with `list(range(...))` only when you need a real list, for example to change its elements.

---

## 9. Iterating Through Dictionaries and Sets

### Dictionaries

A dictionary stores key-value pairs. Looping over it directly gives you the **keys**. Use `.items()` when you need the values too:

```python
stock = {"apples": 5, "pears": 0, "plums": 12}

for fruit in stock:
    print(fruit)
# Output:
# apples
# pears
# plums

for fruit, quantity in stock.items():
    print(f"{fruit}: {quantity}")
# Output:
# apples: 5
# pears: 0
# plums: 12

print(sum(stock.values()))  # Output: 17
```

Dictionaries keep the order in which the keys were added.

You can't add or remove keys while looping over a dictionary. Loop over a copy of the keys, or build a new dictionary instead:

```python
stock = {"apples": 5, "pears": 0, "plums": 12}

for fruit in list(stock):  # list() makes a copy of the keys
    if stock[fruit] == 0:
        del stock[fruit]

print(stock)  # Output: {'apples': 5, 'plums': 12}
```

**Counting and grouping** are two very common loops, and the `collections` module makes both shorter:

```python
from collections import Counter, defaultdict

votes = ["yes", "no", "yes", "yes"]
print(Counter(votes).most_common(1))  # Output: [('yes', 3)]

# defaultdict(list) creates an empty list the first time a key is used
groups = defaultdict(list)
for word in ["apple", "avocado", "banana"]:
    groups[word[0]].append(word)

print(dict(groups))
# Output: {'a': ['apple', 'avocado'], 'b': ['banana']}
```

### Sets

A set stores **unique** values, and checking whether it contains a value is very fast. Sets have no guaranteed order, so use `sorted()` when the order matters:

```python
tags = {"python", "loops", "python"}

print(len(tags))         # Output: 2
print("loops" in tags)   # Output: True

for tag in sorted(tags):
    print(tag)
# Output:
# loops
# python

frontend = {"css", "js"}
backend = {"sql", "js"}
print(frontend & backend)          # Output: {'js'}
print(sorted(frontend | backend))  # Output: ['css', 'js', 'sql']
```

---

## 10. Comparing Lists and Strings

Strings and lists are both sequences, so you loop over them, index them, and slice them in the same way. They're still different types, made for different jobs:

| | String | List |
|---|---|---|
| Contains | Characters | Elements of any type |
| Can be changed? | No, it's immutable | Yes, it's mutable |
| Slicing returns | A new string | A new list |
| Typical methods | `split()`, `join()`, `replace()` | `append()`, `pop()`, `sort()` |

```python
word = "loop"

for letter in word:
    print(letter)
# Output:
# l
# o
# o
# p

print(word[0], word[-1])  # Output: l p
print(word[::-1])         # Output: pool
```

Because strings are immutable, any operation that seems to change one creates a new string. To transform the pieces of a string, split it into a list, work on the list, and join it again:

```python
title = "python iteration guide"

words = [word.capitalize() for word in title.split()]

print(words)            # Output: ['Python', 'Iteration', 'Guide']
print(" ".join(words))  # Output: Python Iteration Guide
```

---

## 11. Understanding Comprehensions

A list comprehension builds a list from any iterable in a single expression. The syntax is:

```text
new_list = [expression for item in iterable if condition]
```

* `expression`: what goes into the new list for each item.
* `item`: the variable that holds the current element.
* `iterable`: where the elements come from.
* `if condition` (optional): keeps only the items that pass the test.

Compare the traditional loop with the comprehension:

```python
# Traditional loop
squares = []
for number in range(1, 7):
    if number % 2 == 0:
        squares.append(number ** 2)

# Equivalent comprehension
same_squares = [number ** 2 for number in range(1, 7) if number % 2 == 0]

print(squares)       # Output: [4, 16, 36]
print(same_squares)  # Output: [4, 16, 36]
```

The expression comes first in the code, but it runs last:

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: Order of execution of a list comprehension
    accDescr: The for part takes the numbers 1 to 6, the if part keeps 2, 4, and 6, and the expression turns them into 4, 16, and 36.
    A["1. for<br/>1 to 6"] --> B["2. if<br/>2, 4, 6"]
    B --> C["3. expression<br/>4, 16, 36"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class C key
```

**An `if` at the end filters. An `if...else` at the beginning chooses a value:**

```python
numbers = [1, 2, 3, 4]

print([n for n in numbers if n > 2])                        # Output: [3, 4]
print(["big" if n > 2 else "small" for n in numbers])
# Output: ['small', 'small', 'big', 'big']
```

The same syntax also creates dictionaries, sets, and generators:

```python
words = ["apple", "fig", "apple"]

lengths = {word: len(word) for word in words}  # Dictionary
unique = {word.upper() for word in words}      # Set
total = sum(len(word) for word in words)       # Generator, no list needed

print(lengths)         # Output: {'apple': 5, 'fig': 3}
print(sorted(unique))  # Output: ['APPLE', 'FIG']
print(total)           # Output: 13
```

You can use more than one `for`. They run in the same order as nested loops, from left to right:

```python
grid = [[1, 2], [3, 4]]

print([number for row in grid for number in row])  # Output: [1, 2, 3, 4]
```

**When to use them:** comprehensions are short, clear, and a little faster than the equivalent loop. Go back to a regular loop when the logic needs several conditions, error handling, or more than two `for` parts. And don't use a comprehension only for its side effects, such as `[print(x) for x in items]`, because it builds a list that nobody uses.

---

## 12. Iterators and Generators

### Iterators

How can a `for` loop work with so many different types? They all follow the same **iterator protocol**:

* An **iterable** has an `__iter__()` method that returns an iterator.
* An **iterator** has a `__next__()` method that returns the next element, and raises `StopIteration` when there are none left.

The built-in functions `iter()` and `next()` call those methods, so you can do by hand what a `for` loop does for you:

```python
letters = ["a", "b"]
iterator = iter(letters)

print(next(iterator))  # Output: a
print(next(iterator))  # Output: b

# The second argument is returned instead of raising StopIteration
print(next(iterator, "nothing left"))  # Output: nothing left
```

```mermaid
sequenceDiagram
    accTitle: What a for loop does behind the scenes
    accDescr: The loop asks the list for an iterator, then calls next repeatedly. It gets a, then b, and ends when the iterator raises StopIteration.
    participant A as List
    participant L as for loop
    participant I as Iterator
    L->>A: iter()
    A-->>L: a new iterator
    L->>I: next()
    I-->>L: a
    Note over L: body runs with a
    L->>I: next()
    I-->>L: b
    Note over L: body runs with b
    L->>I: next()
    I-->>L: StopIteration
    Note over L: loop ends
```

You can make your own objects iterable by writing a class with those methods:

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


print(list(Countdown(3)))  # Output: [3, 2, 1]
```

### Generators

Generators are the easy way to write an iterator. A **generator function** uses `yield` instead of `return`. Each `yield` hands out one value and pauses the function until the next one is requested:

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1


print(list(countdown(3)))  # Output: [3, 2, 1]
```

This is called **lazy evaluation**: values are created only when they're needed, and are never stored together in memory. A generator can even describe an endless sequence, as long as something stops the loop:

```python
def fibonacci():
    current, following = 0, 1
    while True:
        yield current
        current, following = following, current + following


for number in fibonacci():
    if number > 50:
        break
    print(number, end=" ")
# Output: 0 1 1 2 3 5 8 13 21 34
```

### Generator expressions

A **generator expression** looks like a list comprehension with parentheses. Use it when you only need the values once, for example to pass them to `sum()`, `max()`, or `any()`:

```python
import sys

numbers = range(1_000_000)
squares_list = [n ** 2 for n in numbers]
squares_generator = (n ** 2 for n in numbers)

print(sys.getsizeof(squares_list) > 8_000_000)  # Output: True
print(sys.getsizeof(squares_generator) < 300)   # Output: True
```

Combined with `next()`, a generator expression finds the first match and stops there. The second argument is the default for when there's no match:

```python
numbers = [10, 20, 30, 40, 50]

print(next((n for n in numbers if n > 25), None))  # Output: 30
print(next((n for n in numbers if n > 99), None))  # Output: None
```

### Iterable, iterator, or generator?

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: Relationship between iterables, iterators, and generators
    accDescr: Calling iter on an iterable, such as a list, gives an iterator. Calling next on the iterator gives one value. A generator is an iterator created with yield or a generator expression.
    A["Iterable<br/>list, str, dict"] -->|"iter()"| B["Iterator<br/>used once"]
    B -->|"next()"| C["One value"]
    D["Generator<br/>made with yield"] -.->|"is an"| B
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class B key
```

> [!WARNING]
> Iterators and generators can only be used **once**. After that they're empty, and looping over them again gives you nothing, without any error. This includes the results of `map()`, `filter()`, `zip()`, and `enumerate()`.

```python
squares = (n ** 2 for n in [1, 2, 3])

print(list(squares))  # Output: [1, 4, 9]
print(list(squares))  # Output: []
```

---

## 13. Adopting a Functional Approach

In a functional style, you describe **what** you want instead of writing the loop step by step, and you create new values instead of changing the existing ones. That makes code easier to test and to combine.

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: What map, filter, and reduce return
    accDescr: From the list 1, 2, 3, 4, map returns every element transformed, filter returns only the matches, reduce returns a single value, and any returns True or False.
    A["[1, 2, 3, 4]"] -->|"map: double"| B["2, 4, 6, 8<br/>same length"]
    A -->|"filter: even"| C["2, 4<br/>only matches"]
    A -->|"reduce: add"| D["10<br/>one value"]
    A -->|"any: over 3"| E["True<br/>yes or no"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class B,C,D,E key
```

### map() and filter()

`map()` applies a function to each element. `filter()` keeps the elements for which the function returns a truthy value. Both work with any iterable and return a lazy iterator, so use `list()` to see the results:

```python
def double(number):
    return number * 2


def is_even(number):
    return number % 2 == 0


numbers = [1, 2, 3, 4, 5]

print(list(map(double, numbers)))      # Output: [2, 4, 6, 8, 10]
print(list(filter(is_even, numbers)))  # Output: [2, 4]

# With None instead of a function, filter() removes the falsy values
print(list(filter(None, [0, 1, "", "a", None])))  # Output: [1, 'a']
```

In Python, a comprehension is usually preferred when you'd need a `lambda`: `[n * 2 for n in numbers]` is easier to read than `list(map(lambda n: n * 2, numbers))`, and it's faster too. `map()` works well when the function already exists, as in `map(int, texts)`.

### reduce()

`reduce()` combines all the elements into a single value. It calls your function with the result so far and the next element. The third argument is the starting value, and it also prevents an error when the iterable is empty:

```python
from functools import reduce


def multiply(result, number):
    return result * number


print(reduce(multiply, [2, 3, 4], 1))  # Output: 24
print(reduce(multiply, [], 1))         # Output: 1
```

### Use the built-in functions first

Most uses of `reduce()` already have a function with a clear name:

```python
numbers = [4, 8, 15]

print(sum(numbers))                    # Output: 27
print(min(numbers), max(numbers))      # Output: 4 15
print(any(n > 10 for n in numbers))    # Output: True
print(all(n > 10 for n in numbers))    # Output: False
```

`any()` and `all()` stop as soon as the answer is known. On an empty iterable, `any()` returns `False` and `all()` returns `True`.

### Sorting

`sorted()` accepts any iterable and returns a **new list**. The `sort()` method changes the list itself and returns `None`. Both accept `key`, a function that returns the value to compare, and `reverse`:

```python
players = [("Leo", 8), ("Ana", 9), ("Bia", 8)]

by_points = sorted(players, key=lambda player: player[1], reverse=True)
print(by_points)  # Output: [('Ana', 9), ('Leo', 8), ('Bia', 8)]

# A tuple sorts by several rules: most points first, then by name
ranking = sorted(players, key=lambda player: (-player[1], player[0]))
print(ranking)    # Output: [('Ana', 9), ('Bia', 8), ('Leo', 8)]
```

---

## 14. Useful Tools from itertools

The `itertools` module is part of Python and covers many loops you'd otherwise write by hand. All of its functions are lazy:

```python
from itertools import batched, chain, count, islice, pairwise, product

# chain: several iterables, one after another
print(list(chain([1, 2], (3, 4))))  # Output: [1, 2, 3, 4]

# islice: a slice of any iterable, even an endless one
print(list(islice(count(start=10), 3)))  # Output: [10, 11, 12]

# batched: groups of a given size
print(list(batched("abcde", 2)))
# Output: [('a', 'b'), ('c', 'd'), ('e',)]

# pairwise: each element with the next one
print([b - a for a, b in pairwise([10, 15, 12])])  # Output: [5, -3]

# product: every combination, instead of nested loops
print(list(product("AB", [1, 2])))
# Output: [('A', 1), ('A', 2), ('B', 1), ('B', 2)]
```

There's also `groupby()`, which groups **neighboring** elements. Sort the data by the same key first, or the same group will show up more than once. For most grouping tasks, the `defaultdict` from [section 9](#9-iterating-through-dictionaries-and-sets) is simpler.

---

## 15. Efficiency in Loops

What makes a loop slow is rarely the kind of loop. It's **how much work it does in total**, and how that work grows with the data.

### Count the work first

**Big O notation** describes that growth. If a list has `n` elements, how many steps does the code need?

| Growth | Typical code | 1,000 items | 1,000,000 items |
|---|---|---|---|
| O(1), constant | `x in my_set`, `my_list[i]` | 1 | 1 |
| O(log n), logarithmic | Binary search (`bisect`) | 10 | 20 |
| O(n), linear | One loop, `sum()`, `x in my_list` | 1,000 | 1 million |
| O(n log n) | `sorted()` | 10,000 | 20 million |
| O(n²), quadratic | A loop inside a loop | 1 million | 1 trillion |

Anything up to O(n log n) is usually fine. O(n²) is the one to look for: it feels instant with test data, and then freezes with real data.

### Look for the hidden loop

`x in my_list`, `my_list.index(x)`, and `my_list.count(x)` are loops too. Using them inside another loop gives you a nested loop that's easy to miss:

```python
customers = ["ana", "leo", "mia", "bia"]
subscribers = ["mia", "zoe", "ana"]

# O(n²): for each customer, "in" searches the whole list again
slow = [name for name in customers if name in subscribers]

# O(n): build a set once, then each lookup is immediate
lookup = set(subscribers)
fast = [name for name in customers if name in lookup]

print(slow)  # Output: ['ana', 'mia']
print(fast)  # Output: ['ana', 'mia']
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: Searching a list compared with a set
    accDescr: With 10,000 customers and 10,000 subscribers, searching a list in a loop needs up to 100 million comparisons. Building a set takes 10,000 steps and the lookups take another 10,000.
    subgraph SLOW["in a list"]
        direction TB
        A1["10,000<br/>customers"] -->|"each one scans"| A2["10,000<br/>subscribers"]
        A2 --> A3(["Up to 100<br/>million steps"])
    end
    subgraph FAST["in a set"]
        direction TB
        B1["Build the set<br/>10,000 steps"] --> B2["Look up<br/>10,000 times"]
        B2 --> B3(["About 20<br/>thousand steps"])
    end
    SLOW ~~~ FAST
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class A3,B3 key
```

Measured with two lists of the same size (in milliseconds):

| Items in each list | Search in a list | Search in a set |
|---|---|---|
| 1,000 | 3.7 | 0.04 |
| 10,000 | 371 | 0.6 |
| 20,000 | 1,378 | 1.5 |

### Stop as soon as you can

If you only need the first match, don't visit the rest. Use `break`, `next()` with a generator expression, or `any()`. Pass a generator to `any()`, not a list, because the list is built completely before the check even starts:

```python
visited = []


def is_big(number):
    visited.append(number)
    return number > 2


numbers = [1, 2, 3, 4, 5]

print(any(is_big(n) for n in numbers))    # Output: True
print(visited)                            # Output: [1, 2, 3]

visited.clear()
print(any([is_big(n) for n in numbers]))  # Output: True
print(visited)                            # Output: [1, 2, 3, 4, 5]
```

### Use generators for large data

A list holds everything in memory. A generator holds one element at a time, so you can process a file bigger than your computer's memory. Each step takes one line from the previous step, and nothing accumulates:

```python
import io

# Stands in for a huge log file opened with open("app.log")
log_file = io.StringIO("INFO start\nERROR disk full\nINFO ok\nERROR timeout\n")

lines = (line.strip() for line in log_file)
errors = (line for line in lines if line.startswith("ERROR"))
messages = (line.removeprefix("ERROR ") for line in errors)

for message in messages:
    print(message)
# Output:
# disk full
# timeout
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart TD
    accTitle: A generator pipeline
    accDescr: Lines move from the file through strip and the error filter to the loop, one line at a time.
    A["File<br/>any size"] -->|"one line"| B["strip"]
    B -->|"one line"| C["Keep errors"]
    C -->|"one line"| D["Your loop"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class D key
```

### Choose the right structure

* **Removing from the front:** `my_list.pop(0)` moves all the other elements one place. Use `collections.deque` and its `popleft()` method. Emptying a queue of 100,000 elements took 414 ms with a list and 3 ms with a deque.
* **Building a long string:** collect the pieces and use `"".join(pieces)` instead of `text += piece` in a loop. Each `+=` may copy everything written so far.
* **Repeated work:** if something gives the same result in every round, such as compiling a regular expression, sorting, or reading a file, do it once before the loop. The same goes for database queries: one query for all the rows beats one query per row.

```python
from collections import deque

queue = deque(["task 1", "task 2"])

while queue:
    task = queue.popleft()
    print(task)
    if task == "task 1":
        queue.append("task 3")  # New work can be added at the end
# Output:
# task 1
# task 2
# task 3
```

### Does the type of loop matter?

Less than people think. This is the time to double **one million** numbers and store the results:

| Technique | Time |
|---|---|
| NumPy, `array * 2` | 2 ms |
| List comprehension | 38 ms |
| `for` loop with `append()` | 44 ms |
| `for` with `range(len(...))` | 57 ms |
| `map()` with a `lambda` | 58 ms |
| `for` with `enumerate()` | 60 ms |
| `while` with a counter | 111 ms |

* Comprehensions are only slightly faster than a regular loop, so choose between them based on readability.
* Work done in **compiled code** is what really makes a difference. `sum(numbers)` took 6 ms, and the same sum in a `for` loop took 28 ms. Use the built-in functions when there's one for the job, and NumPy for heavy math.
* `while` with a manual counter is the slowest, because Python has to run the comparison and the increment itself.

> [!NOTE]
> These times come from one computer running Python 3.12. Yours will differ, so look at the proportions rather than the exact values. Run [examples/09_loop_efficiency.py](examples/09_loop_efficiency.py) to get your own.

### Measure before optimizing

The `timeit` module runs a piece of code many times and tells you how long it took:

```python
from timeit import timeit

numbers = list(range(1_000))

seconds = timeit(lambda: [n * 2 for n in numbers], number=1_000)
print(f"{seconds:.3f} s")  # Prints something like "0.024 s"
```

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart TD
    accTitle: What to do about a slow loop
    accDescr: Measure first. If the loop is not slow, keep the readable version. If it is, look for hidden nested loops, then for repeated work, and then use built-in functions or NumPy.
    A["Measure it"] --> B{"Is it really<br/>too slow?"}
    B -->|"no"| C["Keep the<br/>readable code"]
    B -->|"yes"| D{"Loop inside<br/>a loop?"}
    D -->|"yes"| E["Use a set<br/>or a dict"]
    D -->|"no"| F{"Repeated or<br/>extra work?"}
    F -->|"yes"| G["Move it out,<br/>or stop early"]
    F -->|"no"| H["Use built-ins<br/>or NumPy"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class C,E,G,H key
```

---

## 16. Common Mistakes

### Removing elements while looping over the list

When you remove an element, the ones after it move back one place, and the loop skips the next one:

```python
numbers = [1, 2, 2, 3]
for number in numbers:
    if number == 2:
        numbers.remove(number)
print(numbers)  # Output: [1, 2, 3]

# Better: create a new list with the elements you want to keep
clean = [number for number in [1, 2, 2, 3] if number != 2]
print(clean)    # Output: [1, 3]
```

### Repeating a list of lists

Multiplying a list copies the **references**, so all the rows are the same list. Use a comprehension to create independent rows:

```python
grid = [[0] * 2] * 2
grid[0][0] = 9
print(grid)  # Output: [[9, 0], [9, 0]]

grid = [[0] * 2 for _ in range(2)]
grid[0][0] = 9
print(grid)  # Output: [[9, 0], [0, 0]]
```

### A quick checklist

1. **Using `range(len(items))` just to read the elements.** Use `for item in items`, or `enumerate()` if you need the index. ([Section 2](#2-iterating-through-lists))
2. **Forgetting that `range()` excludes the last number.** `range(1, 10)` ends at 9. ([Section 8](#8-understanding-range-better))
3. **Reassigning the loop variable to change the list.** `for n in numbers: n = n * 2` changes nothing in the list. Build a new one. ([Section 11](#11-understanding-comprehensions))
4. **Losing data with `zip()`.** It stops at the shortest iterable. Use `strict=True`. ([Section 7](#7-looping-in-parallel-with-zip))
5. **Changing a dictionary while looping over it.** It raises `RuntimeError`. Loop over `list(my_dict)`. ([Section 9](#9-iterating-through-dictionaries-and-sets))
6. **Reusing a generator.** The second loop gets nothing. ([Section 12](#12-iterators-and-generators))
7. **Printing a `map` or `filter` object.** You get something like `<map object at 0x...>`. Wrap it in `list()`. ([Section 13](#13-adopting-a-functional-approach))
8. **Saving the result of `my_list.sort()`.** It returns `None`. Use `sorted(my_list)`. ([Section 13](#13-adopting-a-functional-approach))
9. **Searching a list inside a big loop.** Use a set or a dictionary. ([Section 15](#15-efficiency-in-loops))
10. **Looping over a NumPy array.** Look for a vectorized operation first. ([Section 4](#4-iterating-through-arrays))

---

## 17. Choosing the Right Tool

Start from the result you want:

```mermaid
---
config:
  layout: dagre
  flowchart:
    wrappingWidth: 1000
---
flowchart LR
    accTitle: Choosing an iteration tool
    accDescr: For a new collection use a comprehension. For one element use next with a generator. For a yes or no use any, all, or in. For a single total use sum, min, max, or Counter. For large data use a generator. To only do something with each element, use a for loop.
    A{"What do<br/>you want?"} --> B["A new list<br/>or dict"]
    A --> C["One element"]
    A --> D["A yes or no"]
    A --> E["One total"]
    A --> F["Huge data"]
    A --> G["Just do<br/>something"]
    B --> B1["Comprehension"]
    C --> C1["next() with<br/>a generator"]
    D --> D1["any(), all(),<br/>or in"]
    E --> E1["sum(), max(),<br/>or Counter"]
    F --> F1["Generator"]
    G --> G1["for loop"]
    classDef key fill:#ffe3d3,stroke:#e8590c,color:#2b1206
    class B1,C1,D1,E1,F1,G1 key
```

| Tool | Best for | Lazy? |
|---|---|---|
| `for item in items` | The default loop | - |
| `enumerate()` | Position and value | Yes |
| `zip()` | Several iterables at once | Yes |
| `range()` | Counting, or repeating n times | Yes |
| `while` | An unknown number of rounds | - |
| List, dict, or set comprehension | Building a new collection | No |
| Generator | Large or endless data, used once | Yes |
| `map()`, `filter()` | Applying a function that already exists | Yes |
| `sum()`, `any()`, `max()`, `sorted()` | Common results, with less code | No |
| `itertools` | Combining, slicing, and batching | Yes |
| NumPy operations | Math on many numbers | No |

---

## 18. Exercises and Answers

Try each one before opening the answers.

1. **Transform and filter.** Given `[3, 8, 5, 12]`, double every number and keep only the results greater than 10.
2. **Numbered list.** Print `1. Ana`, `2. Leo`, and `3. Mia` from a list of names, without using `range()`.
3. **Two lists.** Given `["pen", "bag"]` and `[2, 40]`, create a dictionary with the products and their prices.
4. **Count words.** Count how many times each word appears in `"the cat and the dog"`.
5. **Flatten.** Turn `[[1, 2], [3, 4], [5]]` into a single list with a comprehension.
6. **Lazy IDs.** Write an endless generator that produces `"task-1"`, `"task-2"`, and so on, and take only the first three.
7. **First match.** Find the first word with more than 4 letters in `["fig", "apple", "banana"]`, stopping as soon as you find it.
8. **Make it fast.** This function is O(n²). Rewrite it so that it visits each element only once:

    ```python
    def has_duplicates(items):
        return any(items.count(item) > 1 for item in items)
    ```

9. **Moving average.** Given `[10, 20, 30, 40]`, calculate the average of each element and the next one.

<details>
<summary><strong>Show the answers</strong></summary>

```python
from collections import Counter
from itertools import count, islice, pairwise

# 1. Transform and filter
print([n * 2 for n in [3, 8, 5, 12] if n * 2 > 10])  # Output: [16, 24]

# 2. Numbered list
for position, name in enumerate(["Ana", "Leo", "Mia"], start=1):
    print(f"{position}. {name}")
# Output:
# 1. Ana
# 2. Leo
# 3. Mia

# 3. Two lists
print(dict(zip(["pen", "bag"], [2, 40], strict=True)))
# Output: {'pen': 2, 'bag': 40}

# 4. Count words
print(dict(Counter("the cat and the dog".split())))
# Output: {'the': 2, 'cat': 1, 'and': 1, 'dog': 1}

# 5. Flatten
print([n for row in [[1, 2], [3, 4], [5]] for n in row])
# Output: [1, 2, 3, 4, 5]


# 6. Lazy IDs
def task_ids():
    for number in count(start=1):
        yield f"task-{number}"


print(list(islice(task_ids(), 3)))  # Output: ['task-1', 'task-2', 'task-3']

# 7. First match
words = ["fig", "apple", "banana"]
print(next((word for word in words if len(word) > 4), None))  # Output: apple


# 8. Make it fast: remember what you've seen, and stop at the first repeat
def has_duplicates(items):
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False


print(has_duplicates([1, 2, 3, 2]))  # Output: True
print(has_duplicates([1, 2, 3]))     # Output: False

# 9. Moving average
print([(a + b) / 2 for a, b in pairwise([10, 20, 30, 40])])
# Output: [15.0, 25.0, 35.0]
```

</details>

---

## 19. Running the Examples

The [examples](examples) folder has longer programs that combine the ideas in this guide, with data closer to what you'd find in a real project:

| Example | What it does | Sections |
|---|---|---|
| [01_lists_and_loops.py](examples/01_lists_and_loops.py) | Summarizes a product list, cleans up sensor readings, and reads data page by page | [2](#2-iterating-through-lists), [3](#3-controlling-the-loop-break-continue-and-else) |
| [02_unpacking_zip_range.py](examples/02_unpacking_zip_range.py) | Combines lists of grades, unpacks nested data, and splits a list into batches | [5](#5-tuples-and-unpacking) to [8](#8-understanding-range-better) |
| [03_collections.py](examples/03_collections.py) | Reads settings from a text, counts words, and compares guest lists | [9](#9-iterating-through-dictionaries-and-sets), [10](#10-comparing-lists-and-strings) |
| [04_comprehensions_functional.py](examples/04_comprehensions_functional.py) | Filters, updates, and sorts a list of employees | [11](#11-understanding-comprehensions), [13](#13-adopting-a-functional-approach) |
| [05_iterators_generators.py](examples/05_iterators_generators.py) | Builds an iterable class, flattens nested lists, and reads a file lazily | [12](#12-iterators-and-generators), [14](#14-useful-tools-from-itertools) |
| [06_pipelines.py](examples/06_pipelines.py) | Turns a messy CSV into a sales report, in small steps | [12](#12-iterators-and-generators) to [15](#15-efficiency-in-loops) |
| [07_async_iteration.py](examples/07_async_iteration.py) | Runs slow requests one at a time, all at once, and with a limit, using `asyncio` | Extra topic |
| [08_numpy_arrays.py](examples/08_numpy_arrays.py) | Calculates daily revenue with loops, and then without them | [4](#4-iterating-through-arrays) |
| [09_loop_efficiency.py](examples/09_loop_efficiency.py) | Measures the speed and memory of the techniques in this guide | [15](#15-efficiency-in-loops) |

You need Python 3.12 or newer. Only example 08 requires NumPy. Example 09 also runs without it, but leaves out the NumPy measurements.

```bash
python -m pip install numpy

python examples/01_lists_and_loops.py
python examples/06_pipelines.py
```

To check that all the examples work on your computer, run the tests:

```bash
python -m unittest discover tests
```

---

## 20. Summary

1. **Iterables** are objects you can loop over. Lists, tuples, strings, and ranges are sequences, with positions and slicing. Sets, dictionaries, and generators are not.
2. **Use `for item in items` by default.** Add `enumerate()` when you need the position, `zip()` to combine iterables, and `while` when you don't know how many rounds you need.
3. **`break` stops a loop and `continue` skips a round.** The `else` block of a loop runs only when there was no `break`.
4. **NumPy arrays** hold elements of a single type. Use vectorized operations instead of looping over them.
5. **Tuples** are immutable, and unpacking them makes loops over pairs easy to read.
6. **`range()`** calculates its numbers on demand, so it takes almost no memory. The last number is never included.
7. **Dictionaries** give you keys when you loop over them, and pairs with `.items()`. **Sets** hold unique values and have very fast lookups.
8. **Comprehensions** are the clearest way to build a list, dictionary, or set from another iterable.
9. **Iterators and generators** produce one value at a time. They save memory, can be endless, and can only be used once.
10. **`map()`, `filter()`, and `reduce()`** support a functional style, but comprehensions and built-in functions like `sum()` and `any()` are often clearer.
11. **For efficiency,** look for a loop hidden inside another loop, stop early, and let compiled code do the heavy work. Measure before you optimize.

The best way to make these ideas stick is to run the examples, change them, and see what happens.
