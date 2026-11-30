# Sorting Algorithms - Implementation, Performance Measurement and Comparison

**Module:** Algorithms and Data Structures - Université Badji Mokhtar, Annaba (Computer Science Department)
**Instructor:** Dr. Sabri Ghazi
**Author(s):** `<FULL NAME(S)>` - **Group:** `<GROUP>` - **Academic year:** `<YEAR>`

---

## 1. Language and measurement libraries

| Item | Choice |
|---|---|
| Language | **C** (ISO C11), compiled with `gcc 13.3` (`-O2 -Wall -Wextra -pedantic`) |
| Wall-clock time | `clock_gettime(CLOCK_MONOTONIC)` (POSIX) |
| CPU time | `clock_gettime(CLOCK_PROCESS_CPUTIME_ID)` |
| Memory (system) | `getrusage(RUSAGE_SELF).ru_maxrss` - peak resident set size |
| Memory (exact) | `malloc`/`free` wrappers (`src/memtrack.c`, linker option `--wrap`) - exact peak heap bytes requested by the sort |
| Built-in sort | `qsort()` is used **only as a reference** in the comparison and in the tests, never as one of the eight implemented algorithms |

**Why two memory measures?** `ru_maxrss` is the API suggested by the assignment, but Linux updates the resident-page counters in batches, so it cannot see changes smaller than about 256 KB (a 10 000-element Merge Sort buffer is only 40 KB). The `malloc` wrapper gives the exact figure. The tables show the exact figure in the **Memory (MB)** column and the `getrusage` growth in **RSS+ (MB)**; both are exported to the CSV (`peak_rss_mb` is the whole process peak).

**Measurement method** (`src/benchmark.c`)
- Each algorithm sorts **its own copy** of the **same** input array (generated once per size/type with a fixed seed, `42`).
- Only the call to the sorting function is timed (generation, copy, correctness check and printing are outside the timer).
- Every run is executed in a **fresh child process** (`fork`), so `ru_maxrss` belongs to that single run and not to the whole history of the program.
- Time is the **average of 5 runs**; memory is the **maximum** over the runs.
- Exception: Bubble, Selection and Insertion Sort use **1 run** when n >= 50 000 (a single run already takes seconds).
- After timing, the result is checked with `is_sorted()`; the `OK` column shows it.

## 2. Install, compile and run

Requirements: GNU/Linux with `gcc`, GNU `make`, glibc, and a GNU-compatible linker (`--wrap` is used for heap tracking). Python 3 + matplotlib are needed **only** to regenerate the charts.

```bash
git clone https://github.com/<username>/sorting-algorithms.git
cd sorting-algorithms
make              # builds ./sorting
make run          # interactive menu
make test         # builds and runs the correctness tests
./sorting --big   # big array example (100 000 random integers, seed 42)
./sorting --full  # all input types x all sizes -> results/results.csv
python3 tools/plot_results.py   # charts -> results/*.png (optional)
make clean
```

Menu:

```
=========== SORTING ALGORITHMS ===========
1. Bubble Sort      2. Selection Sort    3. Insertion Sort
4. Merge Sort       5. Quick Sort        6. Heap Sort
7. Shell Sort        8. Counting Sort
9. Compare all algorithms     (asks the input type, runs sizes 1 000 ... 100 000, exports results/compare_<type>.csv)
10. Big array example (100 000 integers)
0. Exit
```

For options 1-8 the user chooses the array size (presets or custom) and the input type (random, sorted, reverse, many duplicates). Invalid input (letters, empty line, out-of-range numbers, EOF) never crashes the program. Arrays of 20 elements or fewer are displayed before and after sorting.

## 3. Project structure

```
sorting-algorithms/
├── README.md
├── Makefile
├── .gitignore
├── src/
│   ├── main.c        menu and program entry point
│   ├── sorting.c/.h  the five required and three bonus algorithms (no printing, no measurement)
│   ├── benchmark.c/.h time and memory measurement
│   ├── memtrack.c/.h exact heap accounting (malloc/free wrappers)
│   └── utils.c/.h    reproducible array generation, copy, check, display
├── tests/test_sorting.c   correctness tests (vs qsort, edge cases, 200 000 elements)
├── tools/plot_results.py  chart generation (bonus)
└── results/          results.csv, compare_*.csv, charts, full_run_log.txt
```

## 4. The algorithms

| Algorithm | Best | Average | Worst | Space | Stable | Notes (this implementation) |
|---|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | yes | Early-exit flag: stops when a pass makes no swap, hence O(n) on sorted data |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | no | Always n(n-1)/2 comparisons but at most n-1 swaps |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | yes | Shifts elements instead of swapping; excellent on nearly sorted data |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | yes | Recursive; **one** auxiliary buffer allocated once; recursion depth log₂ n |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) stack | no | **Median-of-three pivot** + Hoare partition; recursion only on the smaller part, so depth <= log₂ n |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | no | Max heap, then repeated extraction |
| Shell Sort | depends on gaps | ~O(n²) | O(n²) | O(1) | no | Halving gap sequence |
| Counting Sort | O(n + k) | O(n + k) | O(n + k) | O(k) | yes | Uses a count array when the value range is at most 10,000,000; otherwise uses Quick Sort to avoid impractical allocation |

**Quick Sort pivot strategy.** The pivot is the median of the first, middle and last elements. This avoids the classic O(n²) behaviour of a first/last pivot on sorted and reverse-sorted data (confirmed below: Quick Sort is among the fastest on those inputs). Hoare partitioning splits equal keys evenly, so inputs with many duplicates stay O(n log n). Recursing on the smaller side and looping on the larger one bounds the stack depth by log₂ n, so even 200 000 sorted elements cannot overflow the stack. A contrived adversarial input could still reach O(n²) (a random pivot would remove that risk).

## 5. Included experimental-results snapshot

The CSV, log, tables, and charts below are included results from an earlier GNU/Linux run of the original five required algorithms. They do not cover Heap, Shell, or Counting Sort and were not regenerated after those algorithms were added. Run `./sorting --full` and then `python3 tools/plot_results.py` on the target machine before presenting results for the eight-algorithm version.

**Machine:** Intel Xeon @ 2.30 GHz, 2 vCPUs, 8 GB RAM, Linux 6.18 (cloud container), gcc 13.3 `-O2`. Absolute times depend on the machine, trends do not. Data: integers in [0, 999 999] (random) or [0, 99] (duplicates), seed 42. Complete data: `results/results.csv`; full console output: `results/full_run_log.txt`.

### 5.1 Big array example (n = 100 000, random, seed 42)

`./sorting --big` (same figures as the "random" table below):

| Algorithm | Time (ms) | Memory (MB) | Rank |
|---|---:|---:|---:|
| Bubble Sort | ~12 900 | 0.000 | 5 |
| Selection Sort | ~9 300 | 0.000 | 4 |
| Insertion Sort | ~770 | 0.000 | 3 |
| Merge Sort | ~8.6 | 0.381 | 2 |
| Quick Sort | ~7.6 | 0.000 | 1 |

The quadratic algorithms take seconds on 100 000 elements, so they were run **once** at 50 000 and 100 000 (5 runs for smaller sizes); Merge and Quick Sort keep 5 runs. Times fluctuate by a few percent between executions.

### 5.2 Comparison for several sizes and input types

#### Random data - wall-clock time (ms)

| Algorithm | 1,000 | 5,000 | 10,000 | 50,000 | 100,000 |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 0.495 | 14.77 | 74.88 | 3,010 | 12,865 |
| Selection Sort | 1.47 | 23.46 | 92.30 | 2,287 | 9,276 |
| Insertion Sort | 0.101 | 2.99 | 12.65 | 163 | 770 |
| Merge Sort | 0.056 | 0.303 | 0.704 | 3.17 | 8.57 |
| Quick Sort | 0.057 | 0.271 | 0.544 | 3.01 | 7.57 |
| qsort (reference) | 0.057 | 0.440 | 0.749 | 4.35 | 11.31 |

Rank at n = 100,000: Bubble 5, Selection 4, Insertion 3, Merge 2, Quick 1

#### Sorted data - wall-clock time (ms)

| Algorithm | 1,000 | 5,000 | 10,000 | 50,000 | 100,000 |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 0.002 | 0.003 | 0.006 | 0.015 | 0.027 |
| Selection Sort | 0.943 | 23.67 | 93.39 | 2,361 | 9,331 |
| Insertion Sort | 0.002 | 0.005 | 0.007 | 0.026 | 0.052 |
| Merge Sort | 0.019 | 0.065 | 0.135 | 0.709 | 1.43 |
| Quick Sort | 0.010 | 0.037 | 0.086 | 0.401 | 0.856 |
| qsort (reference) | 0.025 | 0.072 | 0.147 | 0.787 | 1.69 |

Rank at n = 100,000: Bubble 1, Selection 5, Insertion 2, Merge 4, Quick 3

#### Reverse data - wall-clock time (ms)

| Algorithm | 1,000 | 5,000 | 10,000 | 50,000 | 100,000 |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 0.236 | 4.72 | 19.70 | 518 | 1,962 |
| Selection Sort | 0.855 | 22.71 | 92.25 | 2,332 | 9,311 |
| Insertion Sort | 0.150 | 3.34 | 17.10 | 346 | 1,549 |
| Merge Sort | 0.014 | 0.068 | 0.172 | 0.738 | 1.47 |
| Quick Sort | 0.008 | 0.039 | 0.134 | 0.406 | 0.852 |
| qsort (reference) | 0.021 | 0.090 | 0.239 | 0.988 | 2.08 |

Rank at n = 100,000: Bubble 4, Selection 5, Insertion 3, Merge 2, Quick 1

#### Duplicates data - wall-clock time (ms)

| Algorithm | 1,000 | 5,000 | 10,000 | 50,000 | 100,000 |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 0.507 | 12.16 | 51.98 | 3,083 | 13,302 |
| Selection Sort | 0.919 | 23.37 | 93.28 | 2,388 | 9,443 |
| Insertion Sort | 0.089 | 1.74 | 6.75 | 163 | 664 |
| Merge Sort | 0.042 | 0.218 | 0.447 | 2.26 | 4.76 |
| Quick Sort | 0.030 | 0.174 | 0.322 | 1.56 | 3.21 |
| qsort (reference) | 0.059 | 0.289 | 0.609 | 3.21 | 6.61 |

Rank at n = 100,000: Bubble 5, Selection 4, Insertion 3, Merge 2, Quick 1

#### Memory used by the sort itself (MB, exact, random data)

| Algorithm | 1,000 | 5,000 | 10,000 | 50,000 | 100,000 |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Selection Sort | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Insertion Sort | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Merge Sort | 0.004 | 0.019 | 0.038 | 0.191 | 0.382 |
| Quick Sort | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
"Memory" is the exact heap memory allocated by the sort (array excluded). Bubble, Selection, Insertion and Quick Sort allocate nothing (Quick Sort's O(log n) stack, a few hundred bytes, is not counted by the heap wrapper); Merge Sort needs one buffer of n integers (4 bytes x n), exactly linear: 0.382 MB for 100 000 integers.

Charts (`python3 tools/plot_results.py`):

![Time vs size](results/time_vs_size.png)
![Time at n=100000](results/time_n100000_by_type.png)
![Memory vs size](results/memory_vs_size.png)

## 6. Critical analysis

**Experiments vs theory.**
- *Quadratic growth.* Multiplying n by 10 (10 000 -> 100 000) multiplies Bubble Sort's time on random data by about 170 (75 ms -> 12.9 s) and Selection Sort's by about 100 (92 ms -> 9.3 s): consistent with O(n²) (x100). Bubble's factor is a bit above 100: the 100 000 value is a single run and the data no longer fit in the L1/L2 caches (we did not isolate the exact cause).
- *n log n growth.* Merge and Quick Sort grow by about x12-14 for x10 in n (0.70 -> 8.6 ms and 0.54 -> 7.6 ms), as expected for n log n (x12.5).
- *Best cases.* On sorted data Bubble Sort (early exit) and Insertion Sort drop to O(n): 0.027 ms and 0.052 ms for 100 000 elements, far faster than any n log n algorithm. Selection Sort is the only one that does **not** benefit (9.3 s on sorted data): it always performs n(n-1)/2 comparisons, matching its O(n²) best case.
- *Memory.* Only Merge Sort allocates memory, and its growth is exactly linear (0.004 MB for 1 000 -> 0.382 MB for 100 000), confirming O(n) space; the other four are in place.
- *Surprise: Selection vs Bubble.* On random data Selection Sort is only ~1.4x faster than Bubble at 100 000, although it performs far fewer data moves, and Bubble is faster than Selection for n <= 10 000 and on reverse data (1.96 s vs 9.3 s). Our likely explanation (not verified with a profiler): Bubble's inner loop is cheap and its branches become predictable when the data are mostly ordered, whereas Selection's full scan has a constant cost whatever the input. Theory counts operations; real time also depends on the CPU (branch prediction, caches).
- *Insertion vs Bubble/Selection.* Among the quadratic sorts, Insertion Sort is clearly the best on random data (about 17x faster than Bubble at 100 000) because its inner loop does a cheap shift instead of a swap and stops early.

**Which algorithm for which situation?**
- Large random or unknown data: **Quick Sort** (fastest here, in place, O(log n) extra space) or **Merge Sort** (guaranteed O(n log n), stable, but needs O(n) memory). Both beat the built-in `qsort()` in this test, probably because `qsort()` calls a comparison function through a pointer for every pair, while our code compares `int`s directly.
- Small or nearly sorted data: **Insertion Sort** (or Bubble Sort with early exit) - O(n) with a tiny constant.
- When stability is required: Merge Sort (Insertion and Bubble are stable too, but slow).
- Selection Sort: only when writes are very expensive (at most n-1 swaps); it was the slowest or second slowest in every test.
- Many duplicates: Quick Sort with Hoare partitioning stays fast (3.2 ms for 100 000); a naive Lomuto partition would degrade on this input.

**Problems faced.**
1. *Memory measurement.* `ru_maxrss` is a process-wide high-water mark that never decreases, so measuring several algorithms in one process gives meaningless differences; it also only changes by ~256 KB steps. Solved by running every measurement in its own child process and by adding the exact `malloc` wrapper.
2. *Fair comparison.* Every algorithm sorts a copy of the same array; generation, copy and correctness check are outside the timed region.
3. *Quick Sort pitfalls.* A first/last pivot is O(n²) on sorted input and deep recursion can overflow the stack: solved with median-of-three, Hoare partition and recursion on the smaller half only; tested with 200 000 sorted/reverse/duplicate elements.
4. *Run time.* Quadratic sorts on 100 000 elements take up to ~13 s, so they were measured once at n >= 50 000 (5 runs elsewhere); their relative error is therefore larger.
5. *Input validation bug.* During testing, an empty line was accepted as "0" (exit) because trailing blanks were skipped before checking that digits had been read; fixed and re-tested.

**Limits.** One machine (virtualised, 2 vCPUs, timing noise of a few percent); single run for the slowest cases; only `int` keys; times are for `-O2` and would change without optimisation.

## 7. Tests

`make test` compares every implemented algorithm (and `qsort`) with the expected result: empty and one-element arrays, two/three elements, negative numbers and `INT_MIN`/`INT_MAX`, all-equal arrays, all four input types at sizes 3 to 5 000 with three seeds, and 200 000 elements for the five non-quadratic algorithms. Run it on GNU/Linux before claiming a passing result for this version.

## 8. Bonus items covered

The three bonus sorting algorithms are Heap Sort, Shell Sort, and Counting Sort. The project also includes unit/correctness tests, automatically generated charts, comparison with built-in `qsort()`, four input types, and exact heap tracking.
