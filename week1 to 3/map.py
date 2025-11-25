from functools import reduce

# Lambda function: Add 1
x = lambda a: a + 1
print(x(5))  # Output: 6

# Lambda with multiple arguments
x = lambda a, b, c: a + b + c
print(x(5, 6, 2))  # Output: 13

# Sample list
nums = [1, 2, 3, 4, 5]

# map(): Square each number
squared = list(map(lambda x: x**2, nums))
print("Squared:", squared)

# filter(): Keep even numbers
evens = list(filter(lambda x: x % 2 == 0, nums))
print("Evens:", evens)

# reduce(): Multiply all numbers
product = reduce(lambda a, b: a * b, nums)
print("Product:", product)
