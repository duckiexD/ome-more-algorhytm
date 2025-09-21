import heapq

def dijkstra(graph, start):
    n = len(graph)
    distances = [float('inf')] * n
    distances[start] = 0
    previous = [-1] * n
    visited = [False] * n
    
    priority_queue = [(0, start)]
    
    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        if visited[current_vertex]:
            continue
            
        visited[current_vertex] = True
        
        for neighbor in range(n):
            if graph[current_vertex][neighbor] > 0:  # Только положительные веса
                distance = current_distance + graph[current_vertex][neighbor]
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_vertex
                    heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances, previous

def get_path_dijkstra(previous, start, end):
    path = []
    current = end
    while current != start:
        path.append(current)
        current = previous[current]
    path.append(start)
    return path[::-1]