#include "sorts.h"
#include <stdlib.h>
#include <string.h>

static void swap(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

/* ======================== TRI PAR INSERTION ======================== */

void insertion_sort(int *arr, size_t n) {
    for (size_t i = 1; i < n; i++) {
        int key = arr[i];
        size_t j = i;
        while (j > 0 && arr[j - 1] > key) {
            arr[j] = arr[j - 1];
            j--;
        }
        arr[j] = key;
    }
}

/* ======================== TRI RAPIDE (3 voies) ======================== */

/*
 * Partitionnement Dutch National Flag (3 voies) + mediane de trois.
 * Garantit O(n) sur tableaux constants et evite la degenerescence O(n2).
 * Version iterative avec pile pour eviter les stack overflow.
 */
void quick_sort(int *arr, size_t n) {
    if (n <= 1) return;

    /* Pile manuelle : paires (lo, hi) */
    size_t stack_cap = 128;
    size_t *stack = malloc(stack_cap * 2 * sizeof(size_t));
    if (!stack) return;
    size_t sp = 0;

    stack[sp++] = 0;
    stack[sp++] = n - 1;

    while (sp > 0) {
        size_t hi = stack[--sp];
        size_t lo = stack[--sp];

        if (lo >= hi) continue;

        /* Mediane de trois */
        size_t mid = lo + (hi - lo) / 2;
        if (arr[lo] > arr[mid]) swap(&arr[lo], &arr[mid]);
        if (arr[lo] > arr[hi])  swap(&arr[lo], &arr[hi]);
        if (arr[mid] > arr[hi]) swap(&arr[mid], &arr[hi]);
        int pivot = arr[mid];

        /* Partitionnement 3 voies */
        /* [lo..lt-1] < pivot, [lt..gt] == pivot, [gt+1..hi] > pivot */
        size_t lt = lo;
        size_t gt = hi;
        size_t i = lo;
        while (i <= gt) {
            if (arr[i] < pivot) {
                swap(&arr[lt], &arr[i]);
                lt++;
                i++;
            } else if (arr[i] > pivot) {
                swap(&arr[gt], &arr[i]);
                gt--;
            } else {
                i++;
            }
        }

        /* Agrandir la pile si necessaire */
        if (sp + 4 > stack_cap * 2) {
            stack_cap *= 2;
            size_t *new_stack = realloc(stack, stack_cap * 2 * sizeof(size_t));
            if (!new_stack) { free(stack); return; }
            stack = new_stack;
        }

        /* Empiler le plus grand sous-tableau en premier */
        size_t left_size = (lt > lo) ? lt - lo : 0;
        size_t right_size = (hi > gt) ? hi - gt : 0;
        if (left_size > right_size) {
            if (lt > 0 && lo < lt - 1) { stack[sp++] = lo; stack[sp++] = lt - 1; }
            if (gt + 1 < hi) { stack[sp++] = gt + 1; stack[sp++] = hi; }
        } else {
            if (gt + 1 < hi) { stack[sp++] = gt + 1; stack[sp++] = hi; }
            if (lt > 0 && lo < lt - 1) { stack[sp++] = lo; stack[sp++] = lt - 1; }
        }
    }

    free(stack);
}

/* ======================== TRI FUSION ======================== */

static void merge(int *arr, int *temp, size_t lo, size_t mid, size_t hi) {
    memcpy(temp + lo, arr + lo, (hi - lo + 1) * sizeof(int));

    size_t i = lo, j = mid + 1, k = lo;
    while (i <= mid && j <= hi) {
        if (temp[i] <= temp[j])
            arr[k++] = temp[i++];
        else
            arr[k++] = temp[j++];
    }
    while (i <= mid)
        arr[k++] = temp[i++];
    while (j <= hi)
        arr[k++] = temp[j++];
}

static void mergesort_rec(int *arr, int *temp, size_t lo, size_t hi) {
    if (lo >= hi) return;
    size_t mid = lo + (hi - lo) / 2;
    mergesort_rec(arr, temp, lo, mid);
    mergesort_rec(arr, temp, mid + 1, hi);
    /* Skip fusion si deja trie */
    if (arr[mid] <= arr[mid + 1]) return;
    merge(arr, temp, lo, mid, hi);
}

void merge_sort(int *arr, size_t n) {
    if (n <= 1) return;
    int *temp = malloc(n * sizeof(int));
    if (!temp) return;
    mergesort_rec(arr, temp, 0, n - 1);
    free(temp);
}

/* ======================== TRI A BULLES ======================== */

void bubble_sort(int *arr, size_t n) {
    while (n > 1) {
        size_t last_swap = 0;
        for (size_t j = 0; j < n - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(&arr[j], &arr[j + 1]);
                last_swap = j + 1;
            }
        }
        n = last_swap;
    }
}

/* ======================== TRI PAR SELECTION ======================== */

void selection_sort(int *arr, size_t n) {
    for (size_t i = 0; i < n - 1; i++) {
        size_t min_idx = i;
        for (size_t j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx])
                min_idx = j;
        }
        if (min_idx != i)
            swap(&arr[i], &arr[min_idx]);
    }
}

/* ======================== TRI NATIF (qsort) ======================== */

static int compare_ints(const void *a, const void *b) {
    int ia = *(const int *)a;
    int ib = *(const int *)b;
    return (ia > ib) - (ia < ib);
}

void native_sort(int *arr, size_t n) {
    qsort(arr, n, sizeof(int), compare_ints);
}
