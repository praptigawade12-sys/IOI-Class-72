#Check whether a path exists between two vertices.
def check(graph,s,dest,visited):
    if s == dest:
        return True

    visited[s] = True
    for i in graph[s]:
        if not visited[i]:
            if check(graph,i,dest,visited):
                return True
    else:
        return False

graph = {
0: [1, 2],
1: [0, 3],
2: [0, 4],
3: [1],
4: [2, 5],
5: [4]
}

visited = [False] * len(graph)
s = 0
d = 5

if check(graph,s,d,visited):
    print("There is a path")
else:
    print("There is no path")