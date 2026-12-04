from collections import deque

def nodes_not_in_cycle(n, edges):
    graph = [[] for _ in range(n)]
    indegree = [0] * n

    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    q = deque()

    for i in range(n):
        if indegree[i] == 0:
            q.append(i)

    result = []

    while q:
        node = q.popleft()
        result.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                q.append(neighbor)

    return sorted(result)



n = 6
edges = [
    (0, 1),
    (1, 2),
    (2, 0),  
    (3, 4),
    (4, 5)
]

print(nodes_not_in_cycle(n, edges))