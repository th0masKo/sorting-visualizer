import random
import unittest

from algorithms import ALGORITHMS


def run(sort_fn, data):
    a = list(data)
    events = list(sort_fn(a))
    return a, events


class TestSorts(unittest.TestCase):
    def check_all(self, data):
        for name, fn in ALGORITHMS.items():
            with self.subTest(algorithm=name):
                a, events = run(fn, data)
                self.assertEqual(a, sorted(data))
                self.assertEqual(events[-1], ("done", None, None))
                n = len(data)
                for kind, i, j in events[:-1]:
                    self.assertIn(kind, ("compare", "swap", "overwrite"))
                    self.assertTrue(0 <= i < n)
                    if kind != "overwrite":
                        self.assertTrue(0 <= j < n)

    def test_empty(self):
        self.check_all([])

    def test_single(self):
        self.check_all([42])

    def test_two_elements(self):
        self.check_all([2, 1])
        self.check_all([1, 2])

    def test_all_equal(self):
        self.check_all([7] * 20)

    def test_duplicates(self):
        self.check_all([3, 1, 3, 2, 1, 2, 3, 1])

    def test_negatives(self):
        self.check_all([-5, 3, -1, 0, -9, 8])

    def test_already_sorted(self):
        self.check_all(list(range(50)))

    def test_reversed(self):
        self.check_all(list(range(50, 0, -1)))

    def test_random_many(self):
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(0, 60)
            self.check_all([rng.randint(-100, 100) for _ in range(n)])

    def test_larger_random(self):
        rng = random.Random(2)
        self.check_all([rng.randint(0, 1000) for _ in range(400)])


if __name__ == "__main__":
    unittest.main()