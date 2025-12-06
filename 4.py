import random
import time

def generate_sorted_data(size=100):
    return sorted([random.randint(1, 1000) for _ in range(size)])

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def compare_searches():
    data = generate_sorted_data(1000)
    target = random.choice(data)
    
    start = time.time()
    idx1 = binary_search(data, target)
    time1 = time.time() - start
    
    start = time.time()
    try:
        idx2 = data.index(target)
    except ValueError:
        idx2 = -1
    time2 = time.time() - start
    
    print(f"\nБинарный поиск: индекс {idx1}, время {time1:.6f} сек")
    print(f"Стандартный поиск: индекс {idx2}, время {time2:.6f} сек")

compare_searches()
