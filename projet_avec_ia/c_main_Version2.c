#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <sys/resource.h>
#include "sorts.h"

typedef void (*sort_func_t)(int *, size_t);

typedef struct {
    const char *name;
    sort_func_t func;
} sort_entry_t;

static sort_entry_t sorts[] = {
    {"insertion",  insertion_sort},
    {"quick",      quick_sort},
    {"merge",      merge_sort},
    {"bubble",     bubble_sort},
    {"selection",  selection_sort},
    {"native",     native_sort},
    {NULL, NULL}
};

static int *read_data(const char *filename, size_t *out_n) {
    FILE *f = fopen(filename, "r");
    if (!f) {
        fprintf(stderr, "Erreur: impossible d'ouvrir %s\n", filename);
        exit(1);
    }

    size_t capacity = 1024;
    size_t n = 0;
    int *arr = malloc(capacity * sizeof(int));
    if (!arr) { fclose(f); exit(1); }

    int val;
    while (fscanf(f, "%d", &val) == 1) {
        if (n >= capacity) {
            capacity *= 2;
            arr = realloc(arr, capacity * sizeof(int));
            if (!arr) { fclose(f); exit(1); }
        }
        arr[n++] = val;
    }
    fclose(f);
    *out_n = n;
    return arr;
}

static sort_func_t find_sort(const char *name) {
    for (int i = 0; sorts[i].name != NULL; i++) {
        if (strcmp(sorts[i].name, name) == 0)
            return sorts[i].func;
    }
    return NULL;
}

int main(int argc, char *argv[]) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <fichier_données> <nom_tri>\n", argv[0]);
        fprintf(stderr, "Tris disponibles: ");
        for (int i = 0; sorts[i].name != NULL; i++)
            fprintf(stderr, "%s ", sorts[i].name);
        fprintf(stderr, "\n");
        return 1;
    }

    const char *data_file = argv[1];
    const char *sort_name = argv[2];

    sort_func_t sort_fn = find_sort(sort_name);
    if (!sort_fn) {
        fprintf(stderr, "Tri inconnu: %s\n", sort_name);
        return 1;
    }

    size_t n;
    int *arr = read_data(data_file, &n);

    /* Mesure mémoire avant */
    struct rusage usage_before;
    getrusage(RUSAGE_SELF, &usage_before);

    /* Mesure du temps */
    struct timespec start, end;
    clock_gettime(CLOCK_MONOTONIC, &start);

    sort_fn(arr, n);

    clock_gettime(CLOCK_MONOTONIC, &end);

    /* Mesure mémoire après */
    struct rusage usage_after;
    getrusage(RUSAGE_SELF, &usage_after);

    long time_ns = (end.tv_sec - start.tv_sec) * 1000000000L + (end.tv_nsec - start.tv_nsec);
    long memory_kb = usage_after.ru_maxrss; /* en Ko sur Linux, octets sur macOS */

    /* Vérification que le tableau est trié */
    int sorted = 1;
    for (size_t i = 1; i < n; i++) {
        if (arr[i] < arr[i - 1]) {
            sorted = 0;
            break;
        }
    }

    if (!sorted) {
        fprintf(stderr, "ERREUR: le tableau n'est pas trié après %s!\n", sort_name);
        free(arr);
        return 1;
    }

    /* Sortie CSV: langage,tri,taille,temps_ns,memoire_kb */
    printf("C,%s,%zu,%ld,%ld\n", sort_name, n, time_ns, memory_kb);

    free(arr);
    return 0;
}