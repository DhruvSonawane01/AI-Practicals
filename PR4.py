# N-Queens Problem using Backtracking (Branch and Bound) 

# Places N queens on an NxN board so none attack each other 

  

N = 4 

board      = [[0] * N for _ in range(N)] 

col        = [False] * N 

diag1      = [False] * (2 * N)   # row + col 

diag2      = [False] * (2 * N)   # row - col + N 

  

def print_board(): 

    for row in board: 

        print(" ".join(str(c) for c in row)) 

    print() 

  

def solve(row): 

    if row == N: 

        print_board() 

        return True 

    for c in range(N): 

        if not col[c] and not diag1[row + c] and not diag2[row - c + N]: 

            board[row][c]      = 1 

            col[c]             = True 

            diag1[row + c]     = True 

            diag2[row - c + N] = True 

  

            if solve(row + 1): 

                return True 

  

            board[row][c]      = 0 

            col[c]             = False 

            diag1[row + c]     = False 

            diag2[row - c + N] = False 

    return False 

  

def main(): 

    solve(0) 

  

main() 