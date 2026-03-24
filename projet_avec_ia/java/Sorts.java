import java.util.Arrays;

public class Sorts {

    private static void swap(int[] arr, int i, int j) {
        int tmp = arr[i];
        arr[i] = arr[j];
        arr[j] = tmp;
    }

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

    // ======================== TRI RAPIDE (3 voies) ========================

    /*
     * Partitionnement Dutch National Flag (3 voies) + mediane de trois.
     * Iteratif avec pile pour eviter les stack overflow sur grands tableaux.
     */
    public static void quickSort(int[] arr) {
        if (arr.length <= 1) return;

        int[] stack = new int[128];
        int sp = 0;
        stack[sp++] = 0;
        stack[sp++] = arr.length - 1;

        while (sp > 0) {
            int hi = stack[--sp];
            int lo = stack[--sp];
            if (lo >= hi) continue;

            // Mediane de trois
            int mid = lo + (hi - lo) / 2;
            if (arr[lo] > arr[mid]) swap(arr, lo, mid);
            if (arr[lo] > arr[hi])  swap(arr, lo, hi);
            if (arr[mid] > arr[hi]) swap(arr, mid, hi);
            int pivot = arr[mid];

            // Partitionnement 3 voies
            // [lo..lt-1] < pivot, [lt..gt] == pivot, [gt+1..hi] > pivot
            int lt = lo;
            int gt = hi;
            int i = lo;
            while (i <= gt) {
                if (arr[i] < pivot) {
                    swap(arr, lt, i);
                    lt++;
                    i++;
                } else if (arr[i] > pivot) {
                    swap(arr, gt, i);
                    gt--;
                } else {
                    i++;
                }
            }

            // Agrandir la pile si necessaire
            if (sp + 4 > stack.length) {
                stack = Arrays.copyOf(stack, stack.length * 2);
            }

            // Empiler le plus grand sous-tableau en premier
            int leftSize = lt - lo;
            int rightSize = hi - gt;
            if (leftSize > rightSize) {
                if (lt - 1 > lo) { stack[sp++] = lo; stack[sp++] = lt - 1; }
                if (gt + 1 < hi) { stack[sp++] = gt + 1; stack[sp++] = hi; }
            } else {
                if (gt + 1 < hi) { stack[sp++] = gt + 1; stack[sp++] = hi; }
                if (lt - 1 > lo) { stack[sp++] = lo; stack[sp++] = lt - 1; }
            }
        }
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
        // Skip fusion si deja trie
        if (arr[mid] <= arr[mid + 1]) return;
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

    // ======================== TRI A BULLES ========================

    public static void bubbleSort(int[] arr) {
        int n = arr.length;
        while (n > 1) {
            int lastSwap = 0;
            for (int j = 0; j < n - 1; j++) {
                if (arr[j] > arr[j + 1]) {
                    swap(arr, j, j + 1);
                    lastSwap = j + 1;
                }
            }
            n = lastSwap;
        }
    }

    // ======================== TRI PAR SELECTION ========================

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
