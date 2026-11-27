def add_edge(adj, u, v):
    adj[u].append(v)
    adj[v].append(u)

def DSF_Util(u, adj, visited):
    visited[u] = True

    for i in range(len(adj[u])):
        if (visited[adj[u][i]] == False):
            DSF_Util(adj[u][i], adj, visited)


def count(adj, V):
    visited = [False] * V
    res = 0
    for u in range(V):
        if (visited[u] == False):
            DSF_Util(u,adj, visited)
            res += 1
    return res

V = 7
adj = [[] for i in range(V)]
add_edge(adj,0,1)
add_edge(adj,0,2)
add_edge(adj,0,3)
add_edge(adj,3,4)
add_edge(adj,5,6)
print(count(adj,V))