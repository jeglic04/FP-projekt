
from collections import deque


def tgd(G):
    """
    Izracuna total geodesic distance povezanega
    neusmerjenega grafa G.

    Uporablja BFS in ne nasteva vseh najkrajsih poti.
    Casovna zahtevnost: O(n * (n + m)).
    """

    if not G.is_connected():
        raise ValueError("Graf mora biti povezan.")

    vertices = list(G.vertices())
    n = len(vertices)

    # Indeksi vozlisc za primerjavo neurejenih parov
    index = {v: i for i, v in enumerate(vertices)}

    total = 0

    # BFS iz vsakega vozlisca
    for source in vertices:

        dist = {v: -1 for v in vertices}
        sigma = {v: 0 for v in vertices}

        dist[source] = 0
        sigma[source] = 1

        queue = deque([source])

        while queue:
            u = queue.popleft()

            for v in G.neighbors(u):

                # Prvic odkrijemo vozlisce v
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    sigma[v] = sigma[u]
                    queue.append(v)

                # Nasli smo dodatno najkrajsо pot
                elif dist[v] == dist[u] + 1:
                    sigma[v] += sigma[u]

        # Upostevamo vsak neurejen par samo enkrat
        for v in vertices:
            if index[v] > index[source]:
                total += dist[v] * sigma[v]

    return total



def wiener_index(G):
    """
    Izracuna Wienerjev indeks povezanega grafa.
    """

    if not G.is_connected():
        raise ValueError("Graf mora biti povezan.")

    vertices = list(G.vertices())
    total = 0

    for i, source in enumerate(vertices):
        dist = {v: -1 for v in vertices}
        dist[source] = 0

        queue = deque([source])

        while queue:
            u = queue.popleft()

            for v in G.neighbors(u):
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    queue.append(v)

        # Vsak neurejen par upostevamo samo enkrat
        for target in vertices[i + 1:]:
            total += dist[target]

    return total

def count_cycles(G, k):
    """
    Presteje enostavne cikle dolzine k v grafu G.
    """
    vertices = sorted(G.vertices())
    count = 0

    for start in vertices:
        path = [start]
        visited = {start}

        def dfs(current):
            nonlocal count

            if len(path) == k:
                if G.has_edge(current, start) and path[1] < path[-1]:
                    count += 1
                return

            for v in G.neighbors(current):
                if v > start and v not in visited:
                    visited.add(v)
                    path.append(v)

                    dfs(v)

                    path.pop()
                    visited.remove(v)

        dfs(start)

    return count
#Funkcija prešteje enostavne cikle dolžine k, 
#pri čemer vsak cikel upošteva samo enkrat.