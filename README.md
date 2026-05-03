# goit-algo-hw-04

Homework assignment on recursion and sorting.

## Structure

- `task_1.py` - recursively copy files into folders based on file extension.
- `task_2.py` - visualize the Koch snowflake fractal using a configurable recursion depth.
- `task_3.py` - compare Merge Sort, Insertion Sort, and Timsort using `timeit`.

## Requirements

- Python 3.10+
- dependencies listed in `requirements.txt`

Installation:

```bash
pip install -r requirements.txt
```

## Task 1

The script accepts:

1. a path to the source directory;
2. a path to the destination directory (optional, defaults to `dist`).

Example usage:

```bash
python task_1.py ./source ./dist
```

Or using the default destination:

```bash
python task_1.py ./source
```

What the script does:

- recursively walks all subdirectories;
- copies files into subfolders of the destination directory grouped by extension (`txt`, `jpg`, `pdf`, etc.);
- places files without an extension into the `no_extension` folder;
- handles file/directory access errors gracefully;
- avoids overwriting by adding suffixes `_1`, `_2`, ... when names collide.

## Task 2

The script draws the Koch snowflake using recursion (`turtle`) and lets you specify the recursion level.

Example usage:

```bash
python task_2.py 4
```

If no argument is provided, the default level is `3`.

## Task 3

`task_3.py` implements:

- `merge_sort`;
- `insertion_sort`;
- `timsort` (via Python's built-in `sorted`).

Comparisons are run on the following datasets:

- random;
- sorted;
- reversed;
- nearly sorted.

Array sizes: `2000`, `5000`, and `10000`.

Run:

```bash
python task_3.py
```

### Empirical results (average time, seconds)

|  Size | Dataset       | Merge sort | Insertion sort | Timsort |
| ----: | ------------- | ---------: | -------------: | ------: |
|  2000 | Random        |     0.0052 |         0.0934 | 0.00025 |
|  2000 | Sorted        |     0.0038 |        0.00027 | 0.00003 |
|  2000 | Reversed      |     0.0038 |         0.1904 | 0.00003 |
|  2000 | Nearly sorted |     0.0047 |         0.0090 | 0.00006 |
|  5000 | Random        |     0.0114 |         0.5995 | 0.00067 |
|  5000 | Sorted        |     0.0072 |        0.00065 | 0.00006 |
|  5000 | Reversed      |     0.0098 |         3.4329 | 0.00028 |
|  5000 | Nearly sorted |     0.0379 |         0.2582 | 0.00065 |
| 10000 | Random        |     0.1004 |         8.0828 | 0.00317 |
| 10000 | Sorted        |     0.0653 |        0.00482 | 0.00040 |
| 10000 | Reversed      |     0.0624 |        14.4696 | 0.00018 |
| 10000 | Nearly sorted |     0.0853 |         0.9151 | 0.00139 |

### Conclusions and notes

- **Summary:** Across these experiments `Timsort` (Python's built-in `sorted`) gave the best practical performance overall; `Merge Sort` was predictable and scaled as expected; `Insertion Sort` is only appropriate for very small arrays or short runs.
- **Reproducibility:** Results were produced by running `python task_3.py` (Python 3.10+) and are averages over the `timeit` measurements used in the script (multiple repeats). Timing depends on the machine, Python build, and current system load.
- **Measurement variance:** Reported values are means — for rigorous comparison capture standard deviation or confidence intervals by increasing repeats and collecting raw samples.
- **Limitations:** These microbenchmarks reflect the implementations and dataset sizes used here (array sizes 2000, 5000, 10000). Different data distributions, languages, or highly optimized implementations may change the ranking.
- **In practice:** Just use Python's `sorted()` — it's fast and reliable. Custom sorts like these are useful for learning how algorithms work, but for real code, Timsort is the right choice.

