#include "sorts.h"
#include <stdlib.h>
#include <string.h>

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

/* ======================== TRI RAPIDE ======================== */

static void swap(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

/* Médiane de trois pour le choix du pivot */
static size_t median_of_three(int *arr, size_t lo, size_t hi) {
    size_t mid = lo + (hi - lo) / 2;
    if (arr[lo] > arr[mid]) swap(&arr[lo], &arr[mid]);
    if (arr[lo] > arr[hi])  swap(&arr[lo], &arr[hi]);
    if (arr[mid] > arr[hi]) swap(&arr[mid], &arr[hi]);
    return mid;
}

static void quicksort_rec(int *arr, size_t lo, size_t hi) {
    if (lo >= hi) return;

    size_t pivot_idx = median_of_three(arr, lo, hi);
    swap(&arr[pivot_idx], &arr[hi]);
    int pivot = arr[hi];

    size_t i = lo;
    for (size_t j = lo; j < hi; j++) {
        if (arr[j] <= pivot) {
            swap(&arr[i], &arr[j]);
            i++;
        }
    }
    swap(&arr[i], &arr[hi]);

    if (i > 0 && i - 1 > lo) quicksort_rec(arr, lo, i - 1);
    if (i + 1 < hi) quicksort_rec(arr, i + 1, hi);
}

void quick_sort(int *arr, size_t n) {
    if (n <= 1) return;
    quicksort_rec(arr, 0, n - 1);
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
    merge(arr, temp, lo, mid, hi);
}

void merge_sort(int *arr, size_t n) {
    if (n <= 1) return;
    int *temp = malloc(n * sizeof(int));
    if (!temp) return;
    mergesort_rec(arr, temp, 0, n - 1);
    free(temp);
}

/* ======================== TRI À BULLES ======================== */

void bubble_sort(int *arr, size_t n) {
    for (size_t i = 0; i < n - 1; i++) {
        int swapped = 0;
        for (size_t j = 0; j < n - 1 - i; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(&arr[j], &arr[j + 1]);
                swapped = 1;
            }
        }
        if (!swapped) break;
    }
}

/* ======================== TRI PAR SÉLECTION ======================== */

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