import pandas as pd

a = pd.Series([10, 20, 30, 40, 50])
b = pd.Series([40, 50, 60, 70, 80])

print("Series A:")
print(a)

print("\nSeries B:")
print(b)

# 1. Items not common to both
non_com = a[~a.isin(b)].tolist() + b[~b.isin(a)].tolist()
print("\nItems not common to both Series:")
print(non_com)

# 2. Smallest and largest in Series A
print("\nSmallest element in Series A:\n", a.min())
print("Largest element in Series A:\n", a.max())

# 3. Sum of Series B
print("\nSum of Series B:\n", b.sum())

# 4. Average of Series A
print("\nAverage of Series A:\n", a.mean())

# 5. Median of Series B
print("\nMedian of Series B:\n", b.median())