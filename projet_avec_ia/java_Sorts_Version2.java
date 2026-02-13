import java.util.Arrays;

public class Sorts {

    // ======================== TRI PAR INSERTION ========================
    public static void insertionSort(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int key = arr[i];
            int j = i - 1;
            while (j >= 0 && arr[j] > key) {
                arr[j + 1] = arr[j];
                j--;
            }
            arr[j + 1] = key;
        }
    }

    // ======================== TRI RAPIDE ========================
    public static void quickSort(int[] arr) {
        if (arr.length <= 1) return;
        quickSortRec(arr, 0, arr.length - 1);
    }

    private static void quickSortRec(int[] arr, int lo, int hi) {
        if (lo >= hi) return;

        int pivotIdx = medianOfThree(arr, lo, hi);
        swap(arr, pivotIdx, hi);
        int pivot = arr[hi];

        int i = lo;
        for (int j = lo; j < hi; j++) {
            if (arr[j] <= pivot) {
                swap(arr, i, j);
                i++;
            }
        }
        swap(arr, i, hi);

        if (i - 1 > lo) quickSortRec(arr, lo, i - 1);
        if (i + 1 < hi) quickSortRec(arr, i + 1, hi);
    }

    private static int medianOfThree(int[] arr, int lo, int hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[lo] > arr[mid]) swap(arr, lo, mid);
        if (arr[lo] > arr[hi]) swap(arr, lo, hi);
        if (arr[mid] > arr[hi]) swap(arr, mid, hi);
        return mid;
    }

    private static void swap(int[] arr, int i, int j) {
        int tmp = arr[i];
        arr[i] = arr[j];
        arr[j] = tmp;
    }

    // ======================== TRI FUSION ========================
    public static void mergeSort(int[] arr) {
        if (arr.length <= 1) return;
        int[] temp = new int[arr.length];
        mergeSortRec(arr, temp, 0, arr.length - 1);
    }

    private static void mergeSortRec(int[] arr, int[] temp, int lo, int hi) {
        if (lo >= hi) return;
        int mid = lo + (hi - lo) / 2;
        mergeSortRec(arr, temp, lo, mid);
        mergeSortRec(arr, temp, mid + 1, hi);
        merge(arr, temp, lo, mid, hi);
    }

    private static void merge(int[] arr, int[] temp, int lo, int mid, int hi) {
        System.arraycopy(arr, lo, temp, lo, hi - lo + 1);
        int i = lo, j = mid + 1, k = lo;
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

    // ======================== TRI À BULLES ========================
    public static void bubbleSort(int[] arr) {
        for (int i = 0; i < arr.length - 1; i++) {
            boolean swapped = false;
            for (int j = 0; j < arr.length - 1 - i; j++) {
                if (arr[j] > arr[j + 1]) {
                    swap(arr, j, j + 1);
                    swapped = true;
                }
            }
            if (!swapped) break;
        }
    }

    // ======================== TRI PAR SÉLECTION ========================
    public static void selectionSort(int[] arr) {
        for (int i = 0; i < arr.length - 1; i++) {
            int minIdx = i;
            for (int j = i + 1; j < arr.length; j++) {
                if (arr[j] < arr[minIdx])
                    minIdx = j;
            }
            if (minIdx != i)
                swap(arr, i, minIdx);
        }
    }

    // ======================== TRI NATIF ========================
    public static void nativeSort(int[] arr) {
        Arrays.sort(arr);
    }
}