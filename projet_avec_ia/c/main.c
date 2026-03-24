#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#ifdef _WIN32
#include <windows.h>
#include <psapi.h>
#else
#include <sys/resource.h>
#endif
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

    /* Mesure du temps */
#ifdef _WIN32
    LARGE_INTEGER freq, t_start, t_end;
    QueryPerformanceFrequency(&freq);
    QueryPerformanceCounter(&t_start);
#else
    struct timespec t_start, t_end;
    clock_gettime(CLOCK_MONOTONIC, &t_start);
#endif

    sort_fn(arr, n);

#ifdef _WIN32
    QueryPerformanceCounter(&t_end);
    long long time_ns = (t_end.QuadPart - t_start.QuadPart) * 1000000000LL / freq.QuadPart;

    PROCESS_MEMORY_COUNTERS pmc;
    GetProcessMemoryInfo(GetCurrentProcess(), &pmc, sizeof(pmc));
    long long memory_kb = (long long)pmc.PeakWorkingSetSize / 1024;
#else
    clock_gettime(CLOCK_MONOTONIC, &t_end);
    long long time_ns = (long long)(t_end.tv_sec - t_start.tv_sec) * 1000000000LL
                      + (t_end.tv_nsec - t_start.tv_nsec);

    struct rusage usage;
    getrusage(RUSAGE_SELF, &usage);
    long long memory_kb = usage.ru_maxrss;
#endif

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
    printf("C,%s,%zu,%lld,%lld\n", sort_name, n, time_ns, memory_kb);

    free(arr);
    return 0;
}