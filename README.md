# Sorting Algorithm Visualizer

A desktop application that animates six classic sorting algorithms and benchmarks them on different input patterns. Built in Python with tkinter and no third-party libraries.

![Sorting in progress](screenshots/sorting.png)
![Sorted](screenshots/sorted.png)

## Features

- Six algorithms: Bubble, Insertion, Selection, Merge, Quick and Heap sort
- Start, Pause, Step, speed control and adjustable array size (10 to 200)
- Colour coding: yellow for comparisons, red for swaps or writes, green when sorted
- Live counters for comparisons, swaps or writes, and elapsed time
- Best, average and worst case complexity, space and stability shown for the selected algorithm
- Headless benchmark across five input patterns and three sizes, saved as CSV
- Unit tests that check every algorithm against Python's `sorted()`

## How it works

Each algorithm is a Python generator that `yield`s one event after every step: `compare`, `swap`, `overwrite` or `done`. The algorithm never touches the display. Three different consumers use the same code:

- the GUI pulls one event per animation tick and redraws
- the benchmark drains the events and counts them
- the tests check the final list and the event format

This keeps the algorithm code identical to a normal implementation while making pause, step and speed control possible.

## Project structure

| File | Purpose |
|---|---|
| `algorithms.py` | The six sorting generators and the complexity table |
| `visualizer.py` | tkinter interface, animation loop and metrics panel |
| `benchmark.py` | Headless benchmark that writes `benchmark_results.csv` |
| `tests.py` | Correctness tests |

## Run it

Requires Python 3.8 or newer. tkinter is included with Python on Windows and macOS. On Linux run `sudo apt install python3-tk`.

```
git clone https://github.com/<your-username>/sorting-visualizer.git
cd sorting-visualizer
python visualizer.py
python benchmark.py
python -m unittest tests -v
```

## Algorithms

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
|  Bubble   | O(n) |  O(n²)  | O(n²) |  O(1) |   Yes  |
| Insertion | O(n) |  O(n²)  | O(n²) |  O(1) |   Yes  |
| Selection | O(n²)|  O(n²)  | O(n²) |  O(1) |   No   |
|   Merge   | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
|   Quick   | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
|   Heap    | O(n log n) | O(n log n) | O(n log n) | O(1) | No |

Implementation choices: bubble sort stops early when a pass makes no swaps, insertion sort uses adjacent swaps so each move can be shown, quick sort uses the middle element as the pivot, and merge sort reports array overwrites instead of swaps.

## Benchmark results

The benchmark counts comparisons and writes from the event stream, so those numbers are exact and machine independent. Times are the best of 3 runs on my machine and include generator overhead, so they are only useful for comparing algorithms with each other.

Random input, n = 1000:

| Algorithm | Comparisons | Writes | Time (ms) |
|---|---|---|---|
| Bubble | <value> | <value> | <value> |
| Insertion | <value> | <value> | <value> |
| Selection | 499500 | <value> | <value> |
| Merge | <value> | <value> | <value> |
| Quick | <value> | <value> | <value> |
| Heap | <value> | <value> | <value> |

Observations from the full results in `benchmark_results.csv`:

- Selection sort always makes exactly n(n-1)/2 comparisons, whatever the input.
- Bubble and insertion sort on already sorted input make n-1 comparisons and no writes.
- Insertion sort on nearly sorted input is far cheaper than on random input: <your numbers>.
- <one more observation you found in your own output>

## Limitations

- The highlighted comparison positions in merge sort are approximate, because the merge reads from temporary copies while the array is being overwritten.
- Quick sort partitions with `<`, so inputs with many equal values degrade towards O(n²). Three-way partitioning would fix this.
- Benchmark sizes stop at 1000 because the recursive sorts are nested generators.
- The on-screen timer includes animation delay and is not a performance measurement.
- The canvas is redrawn from scratch on every update, which is fine at 200 bars but would not scale far beyond that.

## Possible improvements

- Three-way quick sort and a median-of-three pivot
- Sound or a step-through explanation panel
- Radix and counting sort
- A benchmark chart inside the app

## About

Personal project built in December 2026 to practise algorithm implementation and analysis.