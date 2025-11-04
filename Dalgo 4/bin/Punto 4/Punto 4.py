import heapq

def jPrim(grafo):
    n = len(grafo)                  
    visitado = [False] * n         
    T = []                          # lista de aristas del árbol

    for start in range(n):
        if not visitado[start]:
            visitado[start] = True
            pq = []  

            for v, w in grafo[start]:
                heapq.heappush(pq, (w, start, v))

            while pq:
                peso, u, v = heapq.heappop(pq)
                if not visitado[v]:
                    visitado[v] = True
                    T.append((u, v, peso))  # se añade la arista

                    for vecino, w in grafo[v]:
                        if not visitado[vecino]:
                            heapq.heappush(pq, (w, v, vecino))

    return T


def jPrim1(grafo):
    n = len(grafo)
    visitado = [False] * n
    T = []

    # Encontrar la arista más liviana
    w_min = float("inf")
    u0, v0 = -1, -1
    for u in range(n):
        for v, w in grafo[u]:
            if w < w_min:
                w_min = w
                u0, v0 = u, v

    if u0 == -1:
        return T
    pq = []
    visitado[u0] = True
    visitado[v0] = True
    T.append((u0, v0, w_min))

    # Insertar aristas desde ambos nodos iniciales
    for v, w in grafo[u0]:
        heapq.heappush(pq, (w, u0, v))
    for v, w in grafo[v0]:
        heapq.heappush(pq, (w, v0, v))

    while pq:
        peso, u, v = heapq.heappop(pq)
        if not visitado[v]:
            visitado[v] = True
            T.append((u, v, peso))
            for vecino, w in grafo[v]:
                if not visitado[vecino]:
                    heapq.heappush(pq, (w, v, vecino))
    return T
