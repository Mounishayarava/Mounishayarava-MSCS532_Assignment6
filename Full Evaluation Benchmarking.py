import random
import time
# Randomized Quickselect
def randomized_select(arr, k):
    if len(arr) == 1:
        return arr[0]
    pivot = random.choice(arr)
    lows = [x for x in arr if x < pivot]
    highs = [x for x in arr if x > pivot]
    pivots = [x for x in arr if x == pivot]
    if k < len(lows):
        return randomized_select(lows, k)
    elif k < len(lows) + len(pivots):
        return pivots[0]
    else:
        return randomized_select(highs, k - len(lows) - len(pivots))
# Deterministic Median of Medians
def deterministic_select(arr, k):
    if len(arr) <= 5:
        return sorted(arr)[k]
    sublists = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [sorted(sublist)[len(sublist)//2] for sublist in sublists]
    median_of_medians = deterministic_select(medians, len(medians)//2)
    lows = [x for x in arr if x < median_of_medians]
    highs = [x for x in arr if x > median_of_medians]
    pivots = [x for x in arr if x == median_of_medians]
    if k < len(lows):
        return deterministic_select(lows, k)
    elif k < len(lows) + len(pivots):
        return median_of_medians
    else:
        return deterministic_select(highs, k - len(lows) - len(pivots))
# MAIN BLOCK
if __name__ == "__main__":
    # Create a random array
    size = 1000
    k = size // 2  # Looking for median
    random.seed(42)
    arr = random.sample(range(1, 10000), size)
    print("Finding the median (k =", k, ") in an array of size", size)
    # Randomized Quickselect
    start_time = time.time()
    rand_result = randomized_select(arr[:], k)
    rand_time = (time.time() - start_time) * 1000
    print("Randomized Quickselect Result:", rand_result)
    print(f"Time taken: {rand_time:.2f} ms")
    # Deterministic Median of Medians
    start_time = time.time()
    det_result = deterministic_select(arr[:], k)
    det_time = (time.time() - start_time) * 1000
    print("\nDeterministic Median of Medians Result:", det_result)
    print(f"Time taken: {det_time:.2f} ms")
    # Verification
    correct = sorted(arr)[k]
    print("\nCorrect Value using Sorted Array:", correct)
    assert rand_result == correct and det_result == correct, "Mismatch in results!"
