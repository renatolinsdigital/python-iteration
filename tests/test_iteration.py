import subprocess
import sys
import unittest
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import reduce
from importlib.util import find_spec
from itertools import batched, groupby, islice
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def run_example(file):
    return subprocess.run([sys.executable, file], capture_output=True, text=True)


class ExamplesTest(unittest.TestCase):
    def test_every_example_runs_without_errors(self):
        files = sorted(EXAMPLES.glob("*.py"))
        self.assertTrue(files, "no examples found")

        # The examples don't depend on each other, so they run at the same time
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(run_example, files))

        for file, result in zip(files, results, strict=True):
            with self.subTest(example=file.name):
                if file.name == "08_numpy_arrays.py" and find_spec("numpy") is None:
                    self.skipTest("NumPy is not installed")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotEqual(result.stdout, "")


class LoopsTest(unittest.TestCase):
    def test_else_runs_only_without_break(self):
        def search(items, wanted):
            for item in items:
                if item == wanted:
                    result = "found"
                    break
            else:
                result = "not found"
            return result

        self.assertEqual(search([1, 2, 3], 2), "found")
        self.assertEqual(search([1, 2, 3], 9), "not found")
        self.assertEqual(search([], 9), "not found")

    def test_removing_while_looping_skips_elements(self):
        numbers = [1, 2, 2, 3]
        for number in numbers:
            if number == 2:
                numbers.remove(number)

        self.assertEqual(numbers, [1, 2, 3])
        self.assertEqual([n for n in [1, 2, 2, 3] if n != 2], [1, 3])

    def test_zip_stops_at_the_shortest_unless_strict(self):
        self.assertEqual(list(zip([1, 2, 3], "ab")), [(1, "a"), (2, "b")])
        with self.assertRaises(ValueError):
            list(zip([1, 2, 3], "ab", strict=True))

    def test_a_range_is_a_sequence_without_its_last_number(self):
        numbers = range(0, 10, 3)

        self.assertEqual(list(numbers), [0, 3, 6, 9])
        self.assertEqual(numbers[-1], 9)
        self.assertNotIn(10, range(1, 10))


class CollectionsTest(unittest.TestCase):
    def test_changing_a_dictionary_while_looping_fails(self):
        stock = {"apples": 5, "pears": 0, "plums": 12}
        with self.assertRaises(RuntimeError):
            for fruit in stock:
                stock.pop(fruit)

        stock = {"apples": 5, "pears": 0, "plums": 12}
        for fruit in list(stock):
            if stock[fruit] == 0:
                del stock[fruit]
        self.assertEqual(stock, {"apples": 5, "plums": 12})

    def test_groupby_only_joins_neighbors(self):
        words = ["apple", "banana", "avocado"]

        def first_letter(word):
            return word[0]

        unsorted_keys = [key for key, _ in groupby(words, key=first_letter)]
        sorted_keys = [key for key, _ in groupby(sorted(words), key=first_letter)]
        self.assertEqual(unsorted_keys, ["a", "b", "a"])
        self.assertEqual(sorted_keys, ["a", "b"])

        groups = defaultdict(list)
        for word in words:
            groups[first_letter(word)].append(word)
        self.assertEqual(groups, {"a": ["apple", "avocado"], "b": ["banana"]})


class TransformingTest(unittest.TestCase):
    def test_sort_changes_the_list_and_sorted_returns_a_copy(self):
        numbers = [3, 1, 2]

        self.assertEqual(sorted(numbers), [1, 2, 3])
        self.assertEqual(numbers, [3, 1, 2])
        self.assertIsNone(numbers.sort())
        self.assertEqual(numbers, [1, 2, 3])

    def test_reduce_needs_a_starting_value_for_empty_lists(self):
        def add(total, number):
            return total + number

        with self.assertRaises(TypeError):
            reduce(add, [])
        self.assertEqual(reduce(add, [], 0), 0)

    def test_batched_keeps_the_last_incomplete_group(self):
        self.assertEqual(list(batched([1, 2, 3], 2)), [(1, 2), (3,)])


class GeneratorsTest(unittest.TestCase):
    def test_a_list_can_be_looped_again_and_a_generator_cannot(self):
        numbers = [1, 2, 3]
        generator = (number for number in numbers)

        self.assertEqual([list(numbers), list(numbers)], [[1, 2, 3], [1, 2, 3]])
        self.assertEqual([list(generator), list(generator)], [[1, 2, 3], []])

    def test_lazy_pipelines_only_process_what_they_need(self):
        processed = []

        def double(number):
            processed.append(number)
            return number * 2

        result = list(islice(map(double, range(1_000)), 3))

        self.assertEqual(result, [0, 2, 4])
        self.assertEqual(processed, [0, 1, 2])


if __name__ == "__main__":
    unittest.main()
