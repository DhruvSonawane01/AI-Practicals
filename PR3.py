# Alpha-Beta Pruning for Minimax game tree search 

# Evaluates a binary game tree and prunes unnecessary branches 

  

MAX_VAL =  1000 

MIN_VAL = -1000 

  

def alpha_beta(depth, node_index, is_max, values, alpha, beta): 

    if depth == 3: 

        return values[node_index] 

  

    if is_max: 

        best = MIN_VAL 

        for i in range(2): 

            val = alpha_beta(depth + 1, node_index * 2 + i, 

                             False, values, alpha, beta) 

            best  = max(best, val) 

            alpha = max(alpha, best) 

            if beta <= alpha: 

                break 

        return best 

    else: 

        best = MAX_VAL 

        for i in range(2): 

            val = alpha_beta(depth + 1, node_index * 2 + i, 

                             True, values, alpha, beta) 

            best = min(best, val) 

            beta = min(beta, best) 

            if beta <= alpha: 

                break 

        return best 

  

def main(): 

    values = [3, 5, 6, 9, 1, 2, 0, -1] 

    result = alpha_beta(0, 0, True, values, MIN_VAL, MAX_VAL) 

    print("Optimal value:", result) 

  

main() 