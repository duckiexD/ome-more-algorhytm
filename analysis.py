from dijkstra import dijkstra
from dijkstra import get_path_dijkstra
from bellman import bellman_ford
from bellman import get_path_bellman_ford



graph = [
    [0, 2, 4, -1, -1, -1],  # A
    [2, 0, 1, 7, -1, -1],   # B
    [4, 1, 0, -1, 3, -1],   # C
    [-1, 7, -1, 0, 2, 5],   # D
    [-1, -1, 3, 2, 0, 1],   # E
    [-1, -1, -1, 5, 1, 0]   # F
]

vertex_names = ['A', 'B', 'C', 'D', 'E', 'F']

print("=== АЛГОРИТМ ДЕЙКСТРЫ ===")
dist_d, prev_d = dijkstra(graph, 0)
for i in range(len(graph)):
    path = get_path_dijkstra(prev_d, 0, i)
    path_names = [vertex_names[p] for p in path]
    print(f"A -> {vertex_names[i]}: {dist_d[i]}, путь: {path_names}")

print("\n=== АЛГОРИТМ БЕЛЛМАНА-ФОРДА ===")
dist_bf, prev_bf = bellman_ford(graph, 0)
for i in range(len(graph)):
    path = get_path_bellman_ford(prev_bf, 0, i)
    path_names = [vertex_names[p] for p in path] if path else "Нет пути"
    print(f"A -> {vertex_names[i]}: {dist_bf[i]}, путь: {path_names}")