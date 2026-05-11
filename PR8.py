# Simulated Annealing for Traveling Salesman Problem (TSP)
# Experiments with a geometric cooling schedule
 
import random
import math
 
def total_distance(route, dist):
    return sum(dist[route[i]][route[(i + 1) % len(route)]]
               for i in range(len(route)))
 
def swap_two(route):
    a, b = random.sample(range(len(route)), 2)
    new_route = route[:]
    new_route[a], new_route[b] = new_route[b], new_route[a]
    return new_route
 
def simulated_annealing(dist, temp=1000, cooling=0.995, min_temp=1e-3):
    n       = len(dist)
    current = list(range(n))
    random.shuffle(current)
    best    = current[:]
    best_d  = total_distance(best, dist)
 
    while temp > min_temp:
        neighbor = swap_two(current)
        curr_d   = total_distance(current, dist)
        neigh_d  = total_distance(neighbor, dist)
        delta    = neigh_d - curr_d
 
        if delta < 0 or random.random() < math.exp(-delta / temp):
            current = neighbor
            if neigh_d < best_d:
                best   = neighbor[:]
                best_d = neigh_d
        temp *= cooling
 
    return best, best_d
 
def main():
    random.seed(0)
    # Distance matrix for 5 cities
    dist = [
        [0, 10, 15, 20, 25],
        [10, 0, 35, 25, 30],
        [15, 35, 0, 30, 10],
        [20, 25, 30, 0, 15],
        [25, 30, 10, 15, 0],
    ]
    route, cost = simulated_annealing(dist)
    print("Best route found:", route)
    print("Total distance  :", cost)
 
main()
