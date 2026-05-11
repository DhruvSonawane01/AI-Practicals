# Selection Sort - Greedy Approach 

# At each step greedily picks the minimum element from 

# the unsorted portion and places it in its correct position 

  

def selection_sort(arr): 

    n = len(arr) 

    for i in range(n - 1): 

        min_idx = i 

        for j in range(i + 1, n): 

            if arr[j] < arr[min_idx]: 

                min_idx = j 

        arr[i], arr[min_idx] = arr[min_idx], arr[i] 

  

def main(): 

    n = int(input("Enter number of elements: ")) 

    arr = [] 

    print("Enter the elements:") 

    for _ in range(n): 

        arr.append(int(input())) 

    selection_sort(arr) 

    print("Sorted array:", " ".join(str(x) for x in arr)) 

  

main() 