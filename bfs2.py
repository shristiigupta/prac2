from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque()
    visited.add(start)
    queue.append(start)
    print("BFS traversal: ", end=" ")
    #print(queue)
    #print(visited)

    while queue:
        node=queue.popleft()
        print(node, end="")
        for neigh in graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)
    print()

#number of vertices
n=int(input("Enter no. of vertices: "))
#read all vertex labels(could be no or string)
print("Enter vertex labels seperated by space:  ")
vertices=input().split()
#build empty adjacency list
graph = {v:[] for v in vertices}
#no of edges
m = int(input("Enter no of edges"))
print("Enter each edge as: u v ")
for _ in range(m):
    u, v = input().split()
    graph[u].append(v)
    graph[v].append(u)
start=input("Enter start vertex for BFS: ")
if start not in graph:
    print("start vertex not in graph!")
else:
    bfs(graph, start)
