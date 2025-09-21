graph = [
    [0, 2, 4, -1, -1, -1],  # A
    [2, 0, 1, 7, -1, -1],   # B
    [4, 1, 0, -1, 3, -1],   # C
    [-1, 7, -1, 0, 2, 5],   # D
    [-1, -1, 3, 2, 0, 1],   # E
    [-1, -1, -1, 5, 1, 0]   # F
]



def bellman_ford(graph, start):
    n = len(graph)
    distances = [float('inf')] * n
    distances[start] = 0
    previous = [-1] * n
    
    # Релаксация ребер (n-1 раз)
    for _ in range(n - 1):
        updated = False
        for u in range(n):
            for v in range(n):
                if graph[u][v] != -1:  # Если есть ребро
                    if distances[u] != float('inf') and distances[u] + graph[u][v] < distances[v]:
                        distances[v] = distances[u] + graph[u][v]
                        previous[v] = u
                        updated = True
        if not updated:
            break
    
    # Проверка на отрицательные циклы
    for u in range(n):
        for v in range(n):
            if graph[u][v] != -1:
                if distances[u] != float('inf') and distances[u] + graph[u][v] < distances[v]:
                    raise ValueError("Граф содержит отрицательный цикл")
    
    return distances, previous

def get_path_bellman_ford(previous, start, end):
    path = []
    current = end
    while current != start:
        path.append(current)
        current = previous[current]
        if current == -1:  # Нет пути
            return []
    path.append(start)
    return path[::-1]