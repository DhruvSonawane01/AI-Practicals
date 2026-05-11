import heapq

def dijkstra(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    
    # Directions: up, down, left, right
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    
    # Priority queue (cost, position)
    pq = []
    heapq.heappush(pq, (0, start))
    
    # Distance dictionary
    dist = {start: 0}
    
    # Parent tracking for path
    parent = {}
    
    while pq:
        cost, current = heapq.heappop(pq)
        
        if current == goal:
            break
        
        for d in directions:
            nr = current[0] + d[0]
            nc = current[1] + d[1]
            
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                new_cost = cost + 1
                
                if (nr, nc) not in dist or new_cost < dist[(nr, nc)]:
                    dist[(nr, nc)] = new_cost
                    heapq.heappush(pq, (new_cost, (nr, nc)))
                    parent[(nr, nc)] = current
    
    # Reconstruct path
    path = []
    node = goal
    
    while node in parent:
        path.append(node)
        node = parent[node]
    
    path.append(start)
    path.reverse()
    
    return path


# Example grid (maze)
grid = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
goal = (4, 4)

path = dijkstra(grid, start, goal)

print("Shortest Path:", path)