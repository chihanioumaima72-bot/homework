"""Time and memory measurement of the sorting algorithms."""

import time
import tracemalloc

from sorting import (bubble_sort, insertion_sort, merge_sort, quick_sort,
                     selection_sort)
from utils import copy_array, generate_array, is_sorted

# (name, function, is_quadratic)
ALGORITHMS = (
    ("Bubble Sort", bubble_sort, True),
    ("Selection Sort", selection_sort, True),
    ("Insertion Sort", insertion_sort, True),
    ("Merge Sort", merge_sort, False),
    ("Quick Sort", quick_sort, False),
)
SIZES = (1_000, 5_000, 10_000, 50_000, 100_000)
RUNS = 5
# Larger arrays take too long for the O(n^2) algorithms in pure Python.
QUADRATIC_LIMIT = 10_000


def measure_time(sort_function, data, runs=RUNS):
    """Return the average wall-clock and CPU times in milliseconds."""
    total_wall = 0.0
    total_cpu = 0.0
    for _ in range(runs):
        array = copy_array(data)
        cpu_start = time.process_time()
        wall_start = time.perf_counter()
        sort_function(array)
        total_wall += time.perf_counter() - wall_start
        total_cpu += time.process_time() - cpu_start
        if not is_sorted(array):
            raise RuntimeError("The array was not sorted correctly.")
    return total_wall * 1000 / runs, total_cpu * 1000 / runs


def measure_memory(sort_function, data):
    """Return the peak memory allocated during one sort, in KB.

    This is a separate run because tracemalloc slows down the execution.
    The input copy is made before tracing starts, so it is not counted.
    """
    array = copy_array(data)
    tracemalloc.start()
    try:
        sort_function(array)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return peak / 1024


def benchmark(name, sort_function, data, runs=RUNS):
    """Measure one algorithm on the given data."""
    wall_ms, cpu_ms = measure_time(sort_function, data, runs)
    return {
        "algorithm": name,
        "size": len(data),
        "runs": runs,
        "wall_ms": wall_ms,
        "cpu_ms": cpu_ms,
        "memory_kb": measure_memory(sort_function, data),
    }


def compare_all(size, input_type):
    """Run all algorithms on the same data and rank them by wall time."""
    data = generate_array(size, input_type)
    results = []
    for name, sort_function, is_quadratic in ALGORITHMS:
        if is_quadratic and size > QUADRATIC_LIMIT:
            result = {"algorithm": name, "size": size, "runs": 0,
                      "wall_ms": None, "cpu_ms": None, "memory_kb": None}
        else:
            print(f"  Running {name} on {size:,} elements...", flush=True)
            result = benchmark(name, sort_function, data)
        result["input_type"] = input_type
        result["rank"] = None
        results.append(result)

    measured = [result for result in results if result["wall_ms"] is not None]
    for result in measured:
        faster = sum(other["wall_ms"] < result["wall_ms"] for other in measured)
        result["rank"] = faster + 1
    return results
