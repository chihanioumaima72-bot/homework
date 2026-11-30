"""Array generation, copy, checking and display."""

import csv
import random

SEED = 42
MAX_VALUE = 1_000_000
INPUT_TYPES = ("random", "sorted", "reversed", "duplicates")


def generate_array(size, input_type="random"):
    """Return a reproducible list of integers of the requested type."""
    generator = random.Random(SEED)
    if input_type == "random":
        return [generator.randint(0, MAX_VALUE) for _ in range(size)]
    if input_type == "sorted":
        return list(range(size))
    if input_type == "reversed":
        return list(range(size - 1, -1, -1))
    if input_type == "duplicates":
        return [generator.randint(0, 9) for _ in range(size)]
    raise ValueError(f"Unknown input type: {input_type}")


def copy_array(array):
    """Return an independent copy of the array."""
    return array[:]


def is_sorted(array):
    """Return True if the array is in non-decreasing order."""
    return all(array[i] <= array[i + 1] for i in range(len(array) - 1))


def print_result(result):
    """Display the measurements of a single run."""
    print(f"\nAlgorithm          : {result['algorithm']}")
    print(f"Array size         : {result['size']:,}")
    print(f"Runs               : {result['runs']}")
    print(f"Average wall time  : {result['wall_ms']:.3f} ms")
    print(f"Average CPU time   : {result['cpu_ms']:.3f} ms")
    print(f"Peak memory        : {result['memory_kb']:.2f} KB")


def print_table(results):
    """Display comparison results as a table."""
    header = (f"{'Algorithm':<16}{'Array size':>12}{'Time (ms)':>14}"
              f"{'CPU (ms)':>14}{'Memory (MB)':>14}{'Rank':>6}")
    print("\n" + header)
    print("-" * len(header))
    for result in results:
        row = f"{result['algorithm']:<16}{result['size']:>12,}"
        if result["wall_ms"] is None:
            row += f"{'skipped':>14}{'-':>14}{'-':>14}{'-':>6}"
        else:
            row += (f"{result['wall_ms']:>14.3f}{result['cpu_ms']:>14.3f}"
                    f"{result['memory_kb'] / 1024:>14.4f}{result['rank']:>6}")
        print(row)


def export_csv(results, path):
    """Write comparison results to a CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["input_type", "algorithm", "array_size", "runs",
                         "wall_time_ms", "cpu_time_ms", "peak_memory_mb",
                         "rank"])
        for result in results:
            row = [result["input_type"], result["algorithm"],
                   result["size"], result["runs"]]
            if result["wall_ms"] is None:
                row += ["skipped", "skipped", "skipped", ""]
            else:
                row += [f"{result['wall_ms']:.3f}", f"{result['cpu_ms']:.3f}",
                        f"{result['memory_kb'] / 1024:.4f}", result["rank"]]
            writer.writerow(row)
