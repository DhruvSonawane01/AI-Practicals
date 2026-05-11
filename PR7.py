# Hill Climbing with Random Restarts for 8-Puzzle 

# Heuristic: number of misplaced tiles (Manhattan not needed for demo) 

  

import random 

  

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0) 

  

def misplaced(state): 

    return sum(1 for i in range(9) if state[i] != 0 and state[i] != GOAL[i]) 

  

def get_neighbors(state): 

    state = list(state) 

    idx   = state.index(0) 

    row, col = divmod(idx, 3) 

    moves = [] 

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]: 

        nr, nc = row + dr, col + dc 

        if 0 <= nr < 3 and 0 <= nc < 3: 

            s = state[:] 

            nidx = nr * 3 + nc 

            s[idx], s[nidx] = s[nidx], s[idx] 

            moves.append(tuple(s)) 

    return moves 

  

def hill_climb(start): 

    current = start 

    for _ in range(1000): 

        if current == GOAL: 

            return current, True 

        neighbors = get_neighbors(current) 

        best = min(neighbors, key=misplaced) 

        if misplaced(best) >= misplaced(current): 

            return current, False   # local optimum 

        current = best 

    return current, False 

  

def random_restart_hill_climb(max_restarts=50): 

    tiles = list(range(9)) 

    for attempt in range(1, max_restarts + 1): 

        random.shuffle(tiles) 

        start = tuple(tiles) 

        result, solved = hill_climb(start) 

        print(f"Restart {attempt}: Start heuristic = {misplaced(start)}") 

        if solved: 

            print(f"Solved in restart {attempt}!") 

            return result 

    print("Could not solve within restart limit.") 

    return None 

  

def print_state(state): 

    for i in range(0, 9, 3): 

        print(state[i:i+3]) 

  

def main(): 

    random.seed(42) 

    result = random_restart_hill_climb() 

    if result: 

        print("Solution state:") 

        print_state(result) 

  

main() 