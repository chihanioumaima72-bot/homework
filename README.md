# Sorting Algorithms: Implementation, Performance Measurement and Comparison

- **Author(s):** [YOUR FULL NAME]
- **Group:** [YOUR GROUP]
- **Academic year:** 2026/2027
- **Module:** Algorithms and Data Structures (Dr. Sabri Ghazi)
- **University:** Université Badji Mokhtar – Annaba, Computer Science Department

## 1. Language and Libraries

- **Language:** Python (tested with Python 3.13.18)
- **Libraries:** standard library only
  - `time.perf_counter()` measures wall-clock time with a high-resolution monotonic clock.
  - `time.process_time()` measures the CPU time of the process.
  - `tracemalloc` measures the peak memory allocated by Python during the sort. It was chosen because it isolates the allocations made after tracing starts, whereas process-level values (`psutil`, `resource`) include the whole interpreter and may not change for small allocations.

### Measurement method

- Each algorithm sorts its own copy of the same input data.
- Only the sorting call is timed. Generation, copying, checking and printing are excluded.
- Times are averages of 5 runs.
- Memory is measured in one additional run, because `tracemalloc` slows down execution. The input array and its copy are not counted, so the value represents the extra memory used by the sort. It is not the total process memory, and it should not be read as an exact measure of call stack usage.
- Arrays are generated with the fixed seed **42**. Random values range from 0 to 1,000,000.
- The rank is based on the average wall-clock time (1 = fastest).

## 2. Installation and Execution

Python 3.8 or later is expected (only 3.13.18 was tested). No installation of packages or compilation is needed.

From the project root:

```bash
python src/main.py
```

Use `python3` instead of `python` if required by your system.

- **Options 1-5:** run one algorithm on random data, with a predefined or custom size (up to 1,000,000). A confirmation is requested before running a quadratic algorithm on more than 10,000 elements.
- **Option 6:** choose an input type, then compare all algorithms on 1,000, 5,000, 10,000, 50,000 and 100,000 elements. The results are saved to `results/comparison_<type>.csv`.
- **Option 0:** exit.

### Big array example

Choose option `6`, then `1` (Random). The last table uses **100,000 random integers** (seed 42). Merge Sort and Quick Sort run on it and their time and memory are displayed.

Bubble, Selection and Insertion Sort are limited to **10,000 elements**. At that size, one random-data run already takes about 1.5 to 3.4 seconds on the test machine. Since quadratic time grows about 100 times when the size is multiplied by 10, one run on 100,000 elements would take roughly 2.5 to 6 minutes per algorithm (an extrapolation, not a measurement), before repeating it 5 times and measuring memory.

### Recursion depth

- Merge Sort halves the range at each call, so its depth is O(log n).
- Quick Sort recurses only on the smaller partition and loops on the larger one, so its depth is also O(log n).

Therefore Python's recursion limit does not need to be changed.

## 3. Algorithms

- **Bubble Sort:** repeatedly swaps adjacent elements that are in the wrong order. An early-exit flag stops the sort when a pass makes no swap.
- **Selection Sort:** finds the minimum of the unsorted part and swaps it into place.
- **Insertion Sort:** inserts each element into the already sorted left part by shifting larger elements.
- **Merge Sort:** recursively sorts two halves and merges them using one temporary buffer.
- **Quick Sort:** partitions the array around a pivot and sorts the two sides. **Pivot strategy: random**, which makes the worst case very unlikely on sorted and reverse-sorted data. Three-way partitioning (`< pivot`, `== pivot`, `> pivot`) handles duplicates efficiently.

| Algorithm | Best time | Average time | Worst time | Space (best) | Space (average) | Space (worst) |
|---|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | O(1) | O(1) |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | O(1) | O(1) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | O(1) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | O(n) | O(n) |
| Quick Sort (this version) | O(n) | O(n log n) | O(n²) | O(1) | O(log n) | O(log n) |

The best case of this Quick Sort occurs when all elements are equal: one three-way partition is enough. With distinct values, its best time is O(n log n).

## 4. Results

### Test machine

- **CPU:** Intel Xeon Processor @ 2.10 GHz, 2 logical CPUs (cloud virtual machine)
- **RAM:** about 7.8 GiB
- **OS:** Ubuntu 24.04.5 LTS (Linux 6.18)

"skipped" means that a quadratic algorithm was not run above 10,000 elements. Skipped algorithms are not ranked. Times depend on the machine and vary between executions.

### Random data

| Algorithm | Array size | Time (ms) | CPU time (ms) | Memory (MB) | Rank |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 1,000 | 29.632 | 29.562 | 0.0002 | 5 |
| Selection Sort | 1,000 | 12.551 | 12.538 | 0.0003 | 3 |
| Insertion Sort | 1,000 | 13.519 | 13.483 | 0.0001 | 4 |
| Merge Sort | 1,000 | 1.170 | 1.174 | 0.0081 | 1 |
| Quick Sort | 1,000 | 1.365 | 1.366 | 0.0006 | 2 |
| Bubble Sort | 5,000 | 879.717 | 878.190 | 0.0002 | 5 |
| Selection Sort | 5,000 | 304.039 | 303.828 | 0.0003 | 3 |
| Insertion Sort | 5,000 | 385.589 | 384.201 | 0.0001 | 4 |
| Merge Sort | 5,000 | 7.668 | 7.673 | 0.0387 | 1 |
| Quick Sort | 5,000 | 8.289 | 8.292 | 0.0007 | 2 |
| Bubble Sort | 10,000 | 3352.102 | 3333.790 | 0.0002 | 5 |
| Selection Sort | 10,000 | 1545.779 | 1534.605 | 0.0003 | 3 |
| Insertion Sort | 10,000 | 1672.373 | 1656.995 | 0.0001 | 4 |
| Merge Sort | 10,000 | 30.095 | 30.103 | 0.0769 | 2 |
| Quick Sort | 10,000 | 18.096 | 18.098 | 0.0008 | 1 |
| Bubble Sort | 50,000 | skipped | skipped | skipped | - |
| Selection Sort | 50,000 | skipped | skipped | skipped | - |
| Insertion Sort | 50,000 | skipped | skipped | skipped | - |
| Merge Sort | 50,000 | 89.794 | 89.783 | 0.3821 | 1 |
| Quick Sort | 50,000 | 100.974 | 100.915 | 0.0010 | 2 |
| Bubble Sort | 100,000 | skipped | skipped | skipped | - |
| Selection Sort | 100,000 | skipped | skipped | skipped | - |
| Insertion Sort | 100,000 | skipped | skipped | skipped | - |
| Merge Sort | 100,000 | 197.167 | 197.127 | 0.7636 | 1 |
| Quick Sort | 100,000 | 239.875 | 236.335 | 0.0010 | 2 |

### Already sorted data

| Algorithm | Array size | Time (ms) | CPU time (ms) | Memory (MB) | Rank |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 1,000 | 0.032 | 0.033 | 0.0002 | 1 |
| Selection Sort | 1,000 | 12.173 | 12.157 | 0.0003 | 5 |
| Insertion Sort | 1,000 | 0.062 | 0.066 | 0.0001 | 2 |
| Merge Sort | 1,000 | 1.022 | 1.023 | 0.0081 | 3 |
| Quick Sort | 1,000 | 1.295 | 1.296 | 0.0005 | 4 |
| Bubble Sort | 5,000 | 0.178 | 0.179 | 0.0002 | 1 |
| Selection Sort | 5,000 | 314.715 | 311.811 | 0.0003 | 5 |
| Insertion Sort | 5,000 | 0.497 | 0.500 | 0.0001 | 2 |
| Merge Sort | 5,000 | 7.226 | 7.173 | 0.0387 | 3 |
| Quick Sort | 5,000 | 8.422 | 8.352 | 0.0008 | 4 |
| Bubble Sort | 10,000 | 0.343 | 0.344 | 0.0002 | 1 |
| Selection Sort | 10,000 | 1436.164 | 1420.777 | 0.0003 | 5 |
| Insertion Sort | 10,000 | 1.102 | 1.106 | 0.0001 | 2 |
| Merge Sort | 10,000 | 20.757 | 20.764 | 0.0769 | 3 |
| Quick Sort | 10,000 | 22.458 | 22.319 | 0.0008 | 4 |
| Bubble Sort | 50,000 | skipped | skipped | skipped | - |
| Selection Sort | 50,000 | skipped | skipped | skipped | - |
| Insertion Sort | 50,000 | skipped | skipped | skipped | - |
| Merge Sort | 50,000 | 86.674 | 84.721 | 0.3821 | 2 |
| Quick Sort | 50,000 | 84.367 | 84.279 | 0.0010 | 1 |
| Bubble Sort | 100,000 | skipped | skipped | skipped | - |
| Selection Sort | 100,000 | skipped | skipped | skipped | - |
| Insertion Sort | 100,000 | skipped | skipped | skipped | - |
| Merge Sort | 100,000 | 147.854 | 147.158 | 0.7636 | 1 |
| Quick Sort | 100,000 | 225.522 | 223.070 | 0.0010 | 2 |

### Reverse-sorted data

| Algorithm | Array size | Time (ms) | CPU time (ms) | Memory (MB) | Rank |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 1,000 | 29.179 | 29.178 | 0.0002 | 5 |
| Selection Sort | 1,000 | 10.479 | 10.481 | 0.0003 | 3 |
| Insertion Sort | 1,000 | 21.175 | 21.154 | 0.0001 | 4 |
| Merge Sort | 1,000 | 0.851 | 0.852 | 0.0081 | 1 |
| Quick Sort | 1,000 | 1.017 | 1.018 | 0.0006 | 2 |
| Bubble Sort | 5,000 | 1070.583 | 1065.577 | 0.0002 | 5 |
| Selection Sort | 5,000 | 308.123 | 304.947 | 0.0003 | 3 |
| Insertion Sort | 5,000 | 813.523 | 810.677 | 0.0001 | 4 |
| Merge Sort | 5,000 | 6.734 | 6.690 | 0.0387 | 1 |
| Quick Sort | 5,000 | 8.083 | 8.085 | 0.0007 | 2 |
| Bubble Sort | 10,000 | 4482.602 | 4457.965 | 0.0002 | 5 |
| Selection Sort | 10,000 | 1468.104 | 1456.317 | 0.0003 | 3 |
| Insertion Sort | 10,000 | 3001.320 | 2973.038 | 0.0001 | 4 |
| Merge Sort | 10,000 | 17.848 | 17.840 | 0.0769 | 1 |
| Quick Sort | 10,000 | 17.978 | 17.977 | 0.0009 | 2 |
| Bubble Sort | 50,000 | skipped | skipped | skipped | - |
| Selection Sort | 50,000 | skipped | skipped | skipped | - |
| Insertion Sort | 50,000 | skipped | skipped | skipped | - |
| Merge Sort | 50,000 | 87.662 | 87.414 | 0.3821 | 1 |
| Quick Sort | 50,000 | 108.104 | 106.131 | 0.0009 | 2 |
| Bubble Sort | 100,000 | skipped | skipped | skipped | - |
| Selection Sort | 100,000 | skipped | skipped | skipped | - |
| Insertion Sort | 100,000 | skipped | skipped | skipped | - |
| Merge Sort | 100,000 | 188.052 | 184.527 | 0.7636 | 1 |
| Quick Sort | 100,000 | 211.354 | 210.387 | 0.0010 | 2 |

### Data with many duplicates (values 0-9)

| Algorithm | Array size | Time (ms) | CPU time (ms) | Memory (MB) | Rank |
|---|---:|---:|---:|---:|---:|
| Bubble Sort | 1,000 | 35.224 | 35.045 | 0.0002 | 5 |
| Selection Sort | 1,000 | 12.689 | 12.320 | 0.0003 | 4 |
| Insertion Sort | 1,000 | 12.261 | 12.228 | 0.0001 | 3 |
| Merge Sort | 1,000 | 1.144 | 1.144 | 0.0081 | 2 |
| Quick Sort | 1,000 | 0.294 | 0.295 | 0.0003 | 1 |
| Bubble Sort | 5,000 | 764.460 | 761.889 | 0.0002 | 5 |
| Selection Sort | 5,000 | 325.169 | 324.491 | 0.0003 | 4 |
| Insertion Sort | 5,000 | 322.975 | 322.625 | 0.0001 | 3 |
| Merge Sort | 5,000 | 7.022 | 7.025 | 0.0387 | 2 |
| Quick Sort | 5,000 | 1.292 | 1.294 | 0.0003 | 1 |
| Bubble Sort | 10,000 | 3045.418 | 3025.644 | 0.0002 | 5 |
| Selection Sort | 10,000 | 1219.518 | 1211.050 | 0.0003 | 3 |
| Insertion Sort | 10,000 | 1273.452 | 1272.401 | 0.0001 | 4 |
| Merge Sort | 10,000 | 22.455 | 22.462 | 0.0769 | 2 |
| Quick Sort | 10,000 | 5.316 | 5.264 | 0.0003 | 1 |
| Bubble Sort | 50,000 | skipped | skipped | skipped | - |
| Selection Sort | 50,000 | skipped | skipped | skipped | - |
| Insertion Sort | 50,000 | skipped | skipped | skipped | - |
| Merge Sort | 50,000 | 121.695 | 121.556 | 0.3821 | 2 |
| Quick Sort | 50,000 | 16.106 | 16.112 | 0.0003 | 1 |
| Bubble Sort | 100,000 | skipped | skipped | skipped | - |
| Selection Sort | 100,000 | skipped | skipped | skipped | - |
| Insertion Sort | 100,000 | skipped | skipped | skipped | - |
| Merge Sort | 100,000 | 248.646 | 246.940 | 0.7636 | 2 |
| Quick Sort | 100,000 | 29.344 | 28.982 | 0.0003 | 1 |

## 5. Critical Analysis

### Do the experiments match the theory?

- **Quadratic algorithms:** on random data, doubling the size from 5,000 to 10,000 multiplied the time by about 3.8 (Bubble), 5.1 (Selection) and 4.3 (Insertion). This is reasonably close to the factor of 4 expected for O(n²).
- **O(n log n) algorithms:** on random data, doubling the size from 50,000 to 100,000 multiplied the time by about 2.2 (Merge) and 2.4 (Quick), close to the expected factor of slightly more than 2.
- **Sorted data:** the early-exit flag lets Bubble Sort finish after one pass. At 10,000 elements it took 0.343 ms, and Insertion Sort took 1.102 ms, which matches their O(n) best case. Selection Sort still took 1,436 ms because it always searches the whole unsorted part.
- **Reverse-sorted data:** this is the worst case for Insertion Sort. At 10,000 elements it took 3,001 ms, compared with 1,672 ms on random data, which is consistent with about twice as many shifts. Bubble Sort was also slower (4,483 ms against 3,352 ms).
- **Many duplicates:** at 100,000 elements, Quick Sort took 29 ms and Merge Sort took 249 ms. With only 10 distinct values, three-way partitioning removes large groups of equal elements at each step.
- **Memory:** the peak for Merge Sort grew linearly, from 0.0081 MB at 1,000 elements to 0.7636 MB at 100,000, because of its buffer. The other algorithms stayed at about 0.001 MB or less. `tracemalloc` is not precise enough here to show the O(log n) stack growth of Quick Sort.

### Which algorithm is best in which situation?

| Situation | Observation and choice |
|---|---|
| Already sorted data | Bubble Sort (with early exit) was the fastest up to 10,000 elements, followed by Insertion Sort. |
| Large random data | Merge Sort was faster than Quick Sort at 50,000 and 100,000 elements. At 10,000, Quick Sort was faster. |
| Large reverse-sorted data | Merge Sort was faster at 50,000 and 100,000 elements. |
| Many duplicates | Quick Sort was the fastest at every tested size. |
| Limited memory | Quick Sort combines good speed with very little extra memory. |
| Guaranteed O(n log n) time or stability | Merge Sort is preferable. This Quick Sort is not stable and has an O(n²) worst case. |

Selection Sort was faster than Insertion Sort on random data in these tests, although both are O(n²). Complexity describes growth, not the constant cost of each operation: Insertion Sort writes to the list at every shift, while Selection Sort mostly compares and swaps at most once per pass. Small differences between Merge Sort and Quick Sort can change between executions.

### Problems and how they were handled

- **Slow quadratic algorithms:** they are limited to 10,000 elements in comparison mode.
- **Measurement overhead:** `tracemalloc` affects speed, so time and memory are measured in separate runs.
- **Recursion depth:** Quick Sort recurses on the smaller partition only.
- **Difficult inputs for Quick Sort:** a random pivot and three-way partitioning are used for sorted data and duplicates.
