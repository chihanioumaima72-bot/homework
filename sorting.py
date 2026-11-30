"""The five sorting algorithms. Each function sorts a list in place."""

import random


def bubble_sort(array):
    """Swap adjacent elements; stop early if a pass makes no swap."""
    for end in range(len(array) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if array[i] > array[i + 1]:
                array[i], array[i + 1] = array[i + 1], array[i]
                swapped = True
        if not swapped:
            break


def selection_sort(array):
    """Move the minimum of the unsorted part to its final position."""
    length = len(array)
    for start in range(length - 1):
        min_index = start
        for i in range(start + 1, length):
            if array[i] < array[min_index]:
                min_index = i
        if min_index != start:
            array[start], array[min_index] = array[min_index], array[start]


def insertion_sort(array):
    """Insert each element into the sorted part on its left."""
    for i in range(1, len(array)):
        current = array[i]
        position = i - 1
        while position >= 0 and array[position] > current:
            array[position + 1] = array[position]
            position -= 1
        array[position + 1] = current


def merge_sort(array):
    """Recursive divide and conquer using one temporary buffer."""
    buffer = [0] * len(array)
    _merge_sort_range(array, buffer, 0, len(array))


def _merge_sort_range(array, buffer, start, end):
    """Sort array[start:end]."""
    if end - start < 2:
        return
    middle = (start + end) // 2
    _merge_sort_range(array, buffer, start, middle)
    _merge_sort_range(array, buffer, middle, end)
    _merge(array, buffer, start, middle, end)


def _merge(array, buffer, start, middle, end):
    """Merge the sorted ranges array[start:middle] and array[middle:end]."""
    for i in range(start, end):
        buffer[i] = array[i]

    left = start
    right = middle
    for i in range(start, end):
        # "<=" takes the left element first on ties, which keeps the sort stable.
        if left < middle and (right >= end or buffer[left] <= buffer[right]):
            array[i] = buffer[left]
            left += 1
        else:
            array[i] = buffer[right]
            right += 1


def quick_sort(array):
    """Quick sort with a random pivot and three-way partitioning.

    A random pivot makes the worst case very unlikely on sorted and
    reverse-sorted data. Grouping the values equal to the pivot keeps
    data with many duplicates fast.
    """
    _quick_sort_range(array, 0, len(array) - 1)


def _quick_sort_range(array, low, high):
    """Sort array[low..high], both bounds included."""
    while low < high:
        smaller_end, greater_start = _partition(array, low, high)
        # Recurse on the smaller side and loop on the larger one,
        # so the recursion depth stays O(log n).
        if smaller_end - low < high - greater_start:
            _quick_sort_range(array, low, smaller_end)
            low = greater_start
        else:
            _quick_sort_range(array, greater_start, high)
            high = smaller_end


def _partition(array, low, high):
    """Split array[low..high] into: < pivot, == pivot, > pivot.

    Return the last index of the first group and
    the first index of the last group.
    """
    pivot = array[random.randint(low, high)]
    less = low
    current = low
    greater = high
    while current <= greater:
        if array[current] < pivot:
            array[less], array[current] = array[current], array[less]
            less += 1
            current += 1
        elif array[current] > pivot:
            array[current], array[greater] = array[greater], array[current]
            greater -= 1
        else:
            current += 1
    return less - 1, greater + 1
