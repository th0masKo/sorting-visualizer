import csv
import random
import sys
import time
from collections import deque

from algorithms import ALGORITHMS

sys.setrecursionlimit(10000)

SIZES = [100, 500, 1000]
PATTERNS = ["Random", "Sorted", "Reversed", "Nearly sorted", "Few unique"]


def make_data(pattern, n, rng):
    if pattern == "Random":
        data = list(range(n))
        rng.shuffle(data)
        return data
    if pattern == "Sorted":
        return list(range(n))
    if pattern == "Reversed":
        return list(range(n, 0, -1))
    if pattern == "Nearly sorted":
        data = list(range(n))
        for _ in range(max(1, n // 20)):
            i = rng.randrange(n)
            j = rng.randrange(n)
            data[i], data[j] = data[j], data[i]
        return data
    return [rng.randrange(10) for _ in range(n)]


def count_events(fn, data):
    a = list(data)
    compares = 0
    writes = 0
    for kind, _, _ in fn(a):
        if kind == "compare":
            compares += 1
        elif kind in ("swap", "overwrite"):
            writes += 1
    return a, compares, writes


def time_it(fn, data, repeats=3):
    best = float("inf")
    for _ in range(repeats):
        a = list(data)
        start = time.perf_counter()
        deque(fn(a), maxlen=0)
        best = min(best, time.perf_counter() - start)
    return best * 1000


def run_all():
    rng = random.Random(7)
    rows = []
    for pattern in PATTERNS:
        for n in SIZES:
            data = make_data(pattern, n, rng)
            for name, fn in ALGORITHMS.items():
                result, compares, writes = count_events(fn, data)
                assert result == sorted(data), f"{name} failed on {pattern} n={n}"
                ms = time_it(fn, data)
                rows.append((pattern, n, name, compares, writes, round(ms, 2)))
    return rows


def print_table(rows):
    for pattern in PATTERNS:
        for n in SIZES:
            print(f"\nPattern: {pattern}, n = {n}")
            print(f"{'Algorithm':<16}{'Comparisons':>13}{'Writes':>10}{'Time (ms)':>12}")
            for p, size, name, compares, writes, ms in rows:
                if p == pattern and size == n:
                    print(f"{name:<16}{compares:>13}{writes:>10}{ms:>12.2f}")


def save_csv(rows, path="benchmark_results.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["pattern", "n", "algorithm", "comparisons", "writes", "time_ms"])
        writer.writerows(rows)


def main():
    rows = run_all()
    print_table(rows)
    save_csv(rows)
    print("\nSaved benchmark_results.csv")


if __name__ == "__main__":
    main()