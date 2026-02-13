"""
Implémentation des algorithmes de tri en Python.
"""


def insertion_sort(arr):
    """Tri par insertion."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def quick_sort(arr):
    """Tri rapide avec pivot = médiane de trois."""
    if len(arr) <= 1:
        return arr
    _quicksort_rec(arr, 0, len(arr) - 1)
    return arr


def _quicksort_rec(arr, lo, hi):
    if lo >= hi:
        return

    # Médiane de trois
    mid = lo + (hi - lo) // 2
    if arr[lo] > arr[mid]:
        arr[lo], arr[mid] = arr[mid], arr[lo]
    if arr[lo] > arr[hi]:
        arr[lo], arr[hi] = arr[hi], arr[lo]
    if arr[mid] > arr[hi]:
        arr[mid], arr[hi] = arr[hi], arr[mid]

    arr[mid], arr[hi] = arr[hi], arr[mid]
    pivot = arr[hi]

    i = lo
    for j in range(lo, hi):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[hi] = arr[hi], arr[i]

    if i - 1 > lo:
        _quicksort_rec(arr, lo, i - 1)
    if i + 1 < hi:
        _quicksort_rec(arr, i + 1, hi)


def merge_sort(arr):
    """Tri fusion."""
    if len(arr) <= 1:
        return arr
    temp = [0] * len(arr)
    _mergesort_rec(arr, temp, 0, len(arr) - 1)
    return arr


def _mergesort_rec(arr, temp, lo, hi):
    if lo >= hi:
        return
    mid = lo + (hi - lo) // 2
    _mergesort_rec(arr, temp, lo, mid)
    _mergesort_rec(arr, temp, mid + 1, hi)
    _merge(arr, temp, lo, mid, hi)


def _merge(arr, temp, lo, mid, hi):
    temp[lo:hi + 1] = arr[lo:hi + 1]
    i, j, k = lo, mid + 1, lo
    while i <= mid and j <= hi:
        if temp[i] <= temp[j]:
            arr[k] = temp[i]
            i += 1
        else:
            arr[k] = temp[j]
            j += 1
        k += 1
    while i <= mid:
        arr[k] = temp[i]
        i += 1
        k += 1
    while j <= hi:
        arr[k] = temp[j]
        j += 1
        k += 1


def bubble_sort(arr):
    """Tri à bulles avec optimisation (arrêt si aucun échange)."""
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort(arr):
    """Tri par sélection."""
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def native_sort(arr):
    """Tri natif Python (Timsort)."""
    arr.sort()
    return arr