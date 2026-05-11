from collections import deque 

  

def dfs(graph, visited, node): 

    visited[node] = True 

    print(node, end=" ") 

    for neighbor in graph[node]: 

        if not visited[neighbor]: 

            dfs(graph, visited, neighbor) 

  

def bfs(graph, start, num_nodes): 

    visited = [False] * num_nodes 

    queue = deque() 

    visited[start] = True 

    queue.append(start) 

    while queue: 

        node = queue.popleft() 

        print(node, end=" ") 

        for neighbor in graph[node]: 

            if not visited[neighbor]: 

                visited[neighbor] = True 

                queue.append(neighbor) 

  

def main(): 

    v = 5 

    graph = {i: [] for i in range(v)} 

  

    def add_edge(u, w): 

        graph[u].append(w) 

        graph[w].append(u) 

  

    add_edge(0, 1) 

    add_edge(0, 2) 

    add_edge(1, 3) 

    add_edge(1, 4) 

    add_edge(2, 4) 

  

    visited = [False] * v 

    print("DFS Traversal: ", end="") 

    dfs(graph, visited, 0) 

  

    print() 

    print("BFS Traversal: ", end="") 

    bfs(graph, 0, v) 

    print() 

main()