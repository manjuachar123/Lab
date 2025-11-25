import numpy as np
import timeit

# Vectorized sum using NumPy
print(np.sum(np.arange(4)))
print("Time taken by vectorized sum:", end=" ")
print(timeit.timeit('np.sum(np.arange(4))', setup='import numpy as np', number=100000))

# Iterative sum using Python loop
def iterative_sum():
    total = 0
    for item in range(0, 4):
        total += item
    return total

print(iterative_sum())
print("Time taken by iterative sum:", end=" ")
print(timeit.timeit('iterative_sum()', globals=globals(), number=100000))