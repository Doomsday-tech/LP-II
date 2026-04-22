from collections import defaultdict, deque

class Graph:
    def __init__(self):
        self.adj = defaultdict(list)

    # Add edge (undirected)
    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    # Display adjacency list
    def display(self):
        print("\nAdjacency List:")
        for node in self.adj:
            print(node, "->", " ".join(self.adj[node]))

    # BFS Traversal
    def bfs(self, start):
        print("\nBFS:", end=" ")
        visited = set()
        q = deque()

        q.append(start)
        visited.add(start)

        while q:
            curr = q.popleft()
            print(curr, end=" ")

            for neighbor in self.adj[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append(neighbor)
        print()

    # DFS Traversal
    def dfs(self, start):
        print("\nDFS:", end=" ")
        visited = set()
        stack = [start]

        while stack:
            curr = stack.pop()

            if curr not in visited:
                print(curr, end=" ")
                visited.add(curr)

                for neighbor in self.adj[curr]:
                    if neighbor not in visited:
                        stack.append(neighbor)
        print()

    # Outdegree
    def out_degree(self):
        print("\nOutdegree:")
        for node in self.adj:
            print(f"{node} : {len(self.adj[node])}")

    # Indegree
    def in_degree(self):
        print("\nIndegree:")
        indeg = defaultdict(int)

        for node in self.adj:
            for neighbor in self.adj[node]:
                indeg[neighbor] += 1

        for node in self.adj:
            print(f"{node} : {indeg[node]}")

    # Check connectivity
    def is_connected(self, start):
        visited = set()
        q = deque([start])
        visited.add(start)

        while q:
            curr = q.popleft()
            for neighbor in self.adj[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append(neighbor)

        if len(visited) == len(self.adj):
            print("\nGraph is Connected")
        else:
            print("\nGraph is NOT Connected")


# -------- MAIN --------
g = Graph()

# Map around college
g.add_edge("Katraj", "PICT")
g.add_edge("Bharti", "Katraj")
g.add_edge("Bharti", "PICT")
g.add_edge("Katraj", "SKNCOE")
g.add_edge("PICT", "SKNCOE")
g.add_edge("SKNCOE", "Temple")
g.add_edge("Temple", "Katraj")
g.add_edge("Temple", "Kondhwa")

g.display()
g.in_degree()
g.out_degree()
g.bfs("Katraj")
g.dfs("Katraj")
g.is_connected("Katraj")