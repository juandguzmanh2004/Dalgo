# Estructura Union-Find con path compression
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))  # Cada nodo es su propio padre al inicio
        self.rank = [0] * n           # rank (altura aproximada)

    # SmartFind con compresión de caminos
    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])  # Path compression
        return self.parent[u]

    # Union por rank
    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)
        if rootU != rootV:
            if self.rank[rootU] < self.rank[rootV]:
                self.parent[rootU] = rootV
            elif self.rank[rootU] > self.rank[rootV]:
                self.parent[rootV] = rootU
            else:
                self.parent[rootV] = rootU
                self.rank[rootU] += 1

# Kruskal con SmartFind
def kruskal(edges, n):

    edges.sort()  # Se ordenan por peso
    uf = UnionFind(n)
    mst = []

    for weight, u, v in edges:
        if uf.find(u) != uf.find(v):  # Si no forman ciclo
            uf.union(u, v)
            mst.append((u, v, weight))

    return mst
