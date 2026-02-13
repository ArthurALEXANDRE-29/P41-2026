import java.io.*;
import java.util.*;

public class Main {

    private static int[] readData(String filename) throws IOException {
        List<Integer> list = new ArrayList<>();
        BufferedReader br = new BufferedReader(new FileReader(filename));
        String line;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (!line.isEmpty()) {
                list.add(Integer.parseInt(line));
            }
        }
        br.close();
        return list.stream().mapToInt(Integer::intValue).toArray();
    }

    private static boolean isSorted(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] < arr[i - 1]) return false;
        }
        return true;
    }

    public static void main(String[] args) throws IOException {
        if (args.length < 2) {
            System.err.println("Usage: java Main <fichier_données> <nom_tri>");
            System.err.println("Tris: insertion, quick, merge, bubble, selection, native");
            System.exit(1);
        }

        String dataFile = args[0];
        String sortName = args[1];

        int[] arr = readData(dataFile);
        int n = arr.length;

        // Warm-up JVM
        int[] warmup = Arrays.copyOf(arr, Math.min(1000, n));
        Arrays.sort(warmup);

        Runtime runtime = Runtime.getRuntime();
        runtime.gc();
        long memBefore = runtime.totalMemory() - runtime.freeMemory();

        long startTime = System.nanoTime();

        switch (sortName) {
            case "insertion":  Sorts.insertionSort(arr); break;
            case "quick":      Sorts.quickSort(arr); break;
            case "merge":      Sorts.mergeSort(arr); break;
            case "bubble":     Sorts.bubbleSort(arr); break;
            case "selection":  Sorts.selectionSort(arr); break;
            case "native":     Sorts.nativeSort(arr); break;
            default:
                System.err.println("Tri inconnu: " + sortName);
                System.exit(1);
        }

        long endTime = System.nanoTime();

        runtime.gc();
        long memAfter = runtime.totalMemory() - runtime.freeMemory();

        long timeNs = endTime - startTime;
        long memoryKb = Math.max(0, (memAfter - memBefore) / 1024);

        if (!isSorted(arr)) {
            System.err.println("ERREUR: le tableau n'est pas trié après " + sortName + "!");
            System.exit(1);
        }

        // Sortie CSV: langage,tri,taille,temps_ns,memoire_kb
        System.out.println("Java," + sortName + "," + n + "," + timeNs + "," + memoryKb);
    }
}