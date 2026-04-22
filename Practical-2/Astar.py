import heapq

def a_star(graph, start, goal, heuristic):
    pq = [(0, start)]
    g_cost = {start: 0}
    parent = {start: None}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor, cost in graph[current]:
            new_cost = g_cost[current] + cost
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]
                heapq.heappush(pq, (priority, neighbor))
                parent[neighbor] = current

    return None


graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

heuristic = {
    'A': 6, 'B': 4, 'C': 4,
    'D': 2, 'E': 1, 'F': 0
}

print("Path:", a_star(graph, 'A', 'F', heuristic))