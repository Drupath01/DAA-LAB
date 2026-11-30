# Kruskal's Algorithm in Python

# Find function for Disjoint Set
def find(parent, vertex):
    if parent[vertex] != vertex:
        parent[vertex] = find(parent, parent[vertex])
    return parent[vertex]


# Union function
def union(parent, rank, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)

    if root_u != root_v:
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
        else:
            parent[root_v] = root_u
            rank[root_u] += 1


# User input
vertices = int(input("Enter number of vertices: "))
edges_count = int(input("Enter number of edges: "))

edges = []

print("\nEnter edges in the format: source destination weight")

for i in range(edges_count):
    u, v, weight = map(int, input(f"Edge {i + 1}: ").split())
    edges.append((weight, u, v))

# Sort edges according to weight
edges.sort()

# Initialize parent and rank
parent = list(range(vertices))
rank = [0] * vertices

mst = []
total_cost = 0

# Kruskal's Algorithm
for weight, u, v in edges:
    if find(parent, u) != find(parent, v):
        union(parent, rank, u, v)
        mst.append((u, v, weight))
        total_cost += weight

# Display MST
print("\nMinimum Spanning Tree (MST):")
for u, v, weight in mst:
    print(f"{u} -- {v} = {weight}")

print("Total cost of MST:", total_cost)