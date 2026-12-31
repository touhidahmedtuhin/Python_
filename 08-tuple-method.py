# Tuple only has 2 built-in methods: count() and index()
numbers = (10, 20, 30, 20, 40, 20, 50)

# 1. count(value) -> returns how many times 'value' appears in the tuple
count_20 = numbers.count(20)
print("Count of 20:", count_20)          # Output: 3

# 2. index(value, start, end) -> returns the first index of 'value'
first_index_20 = numbers.index(20)
print("First index of 20:", first_index_20)        # Output: 1

# Search starting from index 2
next_index_20 = numbers.index(20, 2)
print("Index of 20 from index 2:", next_index_20)  # Output: 3

# Search within a slice range [start:end] (index 4 to 6)
ranged_index_20 = numbers.index(20, 4, 7)
print("Index of 20 between 4 and 7:", ranged_index_20)  # Output: 5

# Common built-in functions often used with tuples (not tuple methods)
print("Length:", len(numbers))          # Output: 7
print("Maximum:", max(numbers))         # Output: 50
print("Minimum:", min(numbers))         # Output: 10
print("Sum:", sum(numbers))             # Output: 190
print("Sorted list:", sorted(numbers))  # Output: [10, 20, 20, 20, 30, 40, 50]

#Implicite Tuple
t = 10, 20, 30
print(t)        # (10, 20, 30)
print(type(t))  # <class 'tuple'>

# Swap variables using implicit tuple
a, b = 1, 2
a, b = b, a
print(a, b)  # 2 1
