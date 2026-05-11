# A* Algorithm for grid-based pathfinding 

# Uses Manhattan distance as the heuristic function 

  

import heapq 

  

def heuristic(x, y, goal_x, goal_y): 

    return abs(x - goal_x) + abs(y - goal_y) 

  

def a_star(grid): 

    n = len(grid) 

    m = len(grid[0]) 

    g = [[float('inf')] * m for _ in range(n)] 

    g[0][0] = 0 

    # (f_cost, x, y) 

    heap = [(heuristic(0, 0, n - 1, m - 1), 0, 0)] 

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] 

  

    while heap: 

        f, x, y = heapq.heappop(heap) 

        if x == n - 1 and y == m - 1: 

            return g[x][y] 

        for dx, dy in directions: 

            nx, ny = x + dx, y + dy 

            if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 0: 

                new_g = g[x][y] + 1 

                if new_g < g[nx][ny]: 

                    g[nx][ny] = new_g 

                    h = heuristic(nx, ny, n - 1, m - 1) 

                    heapq.heappush(heap, (new_g + h, nx, ny)) 

    return -1 

  

def main(): 

    grid = [ 

        [0, 0, 0, 1], 

        [1, 0, 0, 0], 

        [1, 1, 0, 1], 

        [0, 0, 0, 0] 

    ] 

    result = a_star(grid) 

    if result != -1: 

        print("Shortest path length:", result) 

    else: 

        print("No path found") 

  

main() 