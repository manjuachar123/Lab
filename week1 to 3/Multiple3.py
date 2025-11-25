from functools import reduce

numbers = list(range(1, 101))
multiples_of_3 = list(filter(lambda x: x % 3 == 0, numbers))
sum_of_multiples_of_3 = reduce(lambda x, y: x + y, multiples_of_3)

print("Multiples of 3:", multiples_of_3)
print("Sum of all multiples of 3:", sum_of_multiples_of_3)


