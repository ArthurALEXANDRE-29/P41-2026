"""
Algorithmes de tri en Python.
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
    """Tri rapide iteratif — partitionnement 3 voies (Dutch National Flag)."""
    if len(arr) <= 1:
        return arr

    stack = [(0, len(arr) - 1)]

    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        # Mediane de trois pour le pivot
        mid = lo + (hi - lo) // 2
        if arr[lo] > arr[mid]:
            arr[lo], arr[mid] = arr[mid], arr[lo]
        if arr[lo] > arr[hi]:
            arr[lo], arr[hi] = arr[hi], arr[lo]
        if arr[mid] > arr[hi]:
            arr[mid], arr[hi] = arr[hi], arr[mid]
        pivot = arr[mid]

        # Partitionnement 3 voies (Dutch National Flag)
        # [lo..lt-1] < pivot, [lt..gt] == pivot, [gt+1..hi] > pivot
        lt = lo
        gt = hi
        i = lo
        while i <= gt:
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[gt], arr[i] = arr[i], arr[gt]
                gt -= 1
            else:
                i += 1

        # Empiler le plus grand en premier, traiter le petit en premier (LIFO)
        # Cela limite la profondeur max de la pile a O(log n)
        left_size = lt - lo
        right_size = hi - gt
        if left_size > right_size:
            stack.append((lo, lt - 1))
            stack.append((gt + 1, hi))
        else:
            stack.append((gt + 1, hi))
            stack.append((lo, lt - 1))

    return arr


def merge_sort(arr):
    """Tri fusion avec skip si deja trie."""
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
    # Skip fusion si deja trie
    if arr[mid] <= arr[mid + 1]:
        return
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
    """Tri a bulles avec borne du dernier echange."""
    n = len(arr)
    while n > 1:
        last_swap = 0
        for j in range(n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                last_swap = j + 1
        n = last_swap
    return arr


def selection_sort(arr):
    """Tri par selection."""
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
