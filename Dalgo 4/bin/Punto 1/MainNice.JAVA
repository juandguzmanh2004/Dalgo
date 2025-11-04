package Punto_1;

import java.util.Random;

public class MainNice {

    // Aristas del grafo de Petersen (dirección base)
    static int[][] PETERSEN = {
        {0,1},{1,2},{2,3},{3,4},{4,0},
        {0,5},{1,6},{2,7},{3,8},{4,9},
        {5,7},{7,9},{9,6},{6,8},{8,5}
    };

    static Graph generateNice(Random rnd) {
        Graph g = new Graph(10);
        for (int[] e : PETERSEN) {
            int u = e[0], v = e[1];
            int w = 1 + rnd.nextInt(50);
            g.addEdge(u, v, w);
        }
        return g;
    }

    public static void main(String[] args) {
        Random rnd = new Random(7L); // semilla fija
        Graph g1 = generateNice(rnd);
        Graph g2 = generateNice(rnd);

        Graph g1_ff = g1.cloneGraph();
        Graph g1_ek = g1.cloneGraph();
        Graph g2_ff = g2.cloneGraph();
        Graph g2_ek = g2.cloneGraph();

        System.out.println("=== GRAFO 1 (capacidades) ===");
        for (int[] e : PETERSEN) {
            int u = e[0], v = e[1];
            System.out.println(u + "->" + v + " cap=" + g1.capacity[u][v]);
        }

        int s = 0, t = 9;

        int f1_ff = FordFulkerson.maxFlow(g1_ff, s, t);
        int f1_ek = EdmondsKarp.maxFlow(g1_ek, s, t);

        System.out.println("\nResultados Grafo 1:");
        System.out.println("Ford-Fulkerson: flujo=" + f1_ff + ", ops=" + FordFulkerson.getOps());
        System.out.println("Edmonds-Karp:   flujo=" + f1_ek + ", ops=" + EdmondsKarp.getOps());

        int f2_ff = FordFulkerson.maxFlow(g2_ff, s, t);
        int f2_ek = EdmondsKarp.maxFlow(g2_ek, s, t);

        System.out.println("\nResultados Grafo 2:");
        System.out.println("Ford-Fulkerson: flujo=" + f2_ff + ", ops=" + FordFulkerson.getOps());
        System.out.println("Edmonds-Karp:   flujo=" + f2_ek + ", ops=" + EdmondsKarp.getOps());
    }
}
