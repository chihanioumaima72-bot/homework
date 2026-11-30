"""Menu and program entry point."""

from pathlib import Path

from benchmark import (ALGORITHMS, QUADRATIC_LIMIT, SIZES, benchmark,
                       compare_all)
from utils import (INPUT_TYPES, export_csv, generate_array, print_result,
                   print_table)

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
MAX_CUSTOM_SIZE = 1_000_000


def show_menu():
    """Display the main menu."""
    print("\n=========== SORTING ALGORITHMS ===========")
    for number, (name, _, _) in enumerate(ALGORITHMS, start=1):
        print(f"{number}. {name}")
    print("6. Compare all algorithms")
    print("0. Exit")


def read_integer(prompt, minimum, maximum):
    """Ask until the user enters an integer between minimum and maximum."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Please enter a value from {minimum:,} to {maximum:,}.")


def choose_size():
    """Let the user pick a predefined size or enter a custom one."""
    print("\nArray size:")
    for number, size in enumerate(SIZES, start=1):
        print(f"{number}. {size:,}")
    custom_option = len(SIZES) + 1
    print(f"{custom_option}. Custom size")
    choice = read_integer("Your choice: ", 1, custom_option)
    if choice == custom_option:
        return read_integer("Enter the size: ", 1, MAX_CUSTOM_SIZE)
    return SIZES[choice - 1]


def confirm(prompt):
    """Return True if the user answers yes."""
    return input(prompt).strip().lower() in ("y", "yes")


def run_single(index):
    """Run and measure one algorithm on a random array."""
    name, sort_function, is_quadratic = ALGORITHMS[index]
    size = choose_size()
    if is_quadratic and size > QUADRATIC_LIMIT:
        print(f"Warning: {name} is O(n^2) and may take a very long time.")
        if not confirm("Continue? (y/n): "):
            return
    print(f"\nRunning {name}...", flush=True)
    print_result(benchmark(name, sort_function, generate_array(size)))


def run_comparison():
    """Compare all algorithms on every size and export the results."""
    print("\nInput type:")
    for number, input_type in enumerate(INPUT_TYPES, start=1):
        print(f"{number}. {input_type.capitalize()}")
    choice = read_integer("Your choice: ", 1, len(INPUT_TYPES))
    input_type = INPUT_TYPES[choice - 1]

    print(f"\nQuadratic algorithms are skipped above {QUADRATIC_LIMIT:,} "
          "elements. This comparison may take a few minutes.")
    all_results = []
    for size in SIZES:
        results = compare_all(size, input_type)
        print_table(results)
        all_results.extend(results)

    path = RESULTS_DIR / f"comparison_{input_type}.csv"
    try:
        export_csv(all_results, path)
        print(f"\nResults saved to {path}")
    except OSError as error:
        print(f"\nCould not save the results: {error}")


def main():
    """Run the menu until the user chooses to exit."""
    try:
        while True:
            show_menu()
            choice = read_integer("Your choice: ", 0, 6)
            if choice == 0:
                break
            try:
                if choice == 6:
                    run_comparison()
                else:
                    run_single(choice - 1)
            except KeyboardInterrupt:
                print("\nOperation cancelled.")
    except (EOFError, KeyboardInterrupt):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
