#ifndef SORTS_H
#define SORTS_H

#include <stddef.h>

void insertion_sort(int *arr, size_t n);
void quick_sort(int *arr, size_t n);
void merge_sort(int *arr, size_t n);
void bubble_sort(int *arr, size_t n);
void selection_sort(int *arr, size_t n);
void native_sort(int *arr, size_t n);

#endif /* SORTS_H */
