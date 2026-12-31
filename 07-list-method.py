#append()
# fruits = ["apple", "banana", "cherry"]
# fruits.append("mango")
# print(fruits)  # ['apple', 'banana', 'cherry', 'mango']


#insert(index, item)
# fruits = ["apple", "banana", "cherry"]
# fruits.insert(1, "mango")  # Index 1-e 'mango' bosbe
# print(fruits)  # ['apple', 'mango', 'banana', 'cherry']


#remove(value)
# fruits = ["apple", "banana", "cherry"]
# fruits.remove("cherry")
# print(fruits)  # ['apple', 'banana']

#pop(index)
# fruits = ["apple", "banana", "cherry"]
# fruits.pop()     # Sesher 'cherry' bad jabe
# fruits.pop(1)    # Index 1-er item bad jabe
# print(fruits)    # ['apple']


#clear() -> remove the entire list
# fruits = ["apple", "banana", "cherry"]
# fruits.clear()
# print(fruits)  # []

#sort()
# fruits = ["banana", "cherry", "apple", "pineapple"]
# fruits.sort()
# print(fruits)  # ['apple', 'banana', 'cherry', 'pineapple']


#  Ulta (Z-A / boro theke choto) sajate:
# fruits.sort(reverse=True)
# print(fruits)  # ['pineapple', 'cherry', 'banana', 'apple']

#reverse()
# fruits = ["apple", "banana", "cherry"]
# fruits.reverse()
# print(fruits)  # ['cherry', 'banana', 'apple']



#.copy()
# fruits = ["apple", "banana", "cherry"]
# x = fruits.copy()
# print(x)  # ['apple', 'banana', 'cherry']


#use list method to copy 
# fruits = ["apple", "banana", "cherry"]
# x = list(fruits)
# print(x)  # ['apple', 'banana', 'cherry']

#Slicing ([:])
# fruits = ["apple", "banana", "cherry"]
# x = fruits[:]          # Full copy
# y = fruits[1:3]        # Index 1 theke 2 porjonto copy -> ['banana', 'cherry']
# print(x)

#extend(iterable)
# num1 = [10, 20, 30, 40]
# num2 = [50, 60, 70, 80]
# num1.extend(num2)
# print(num1)  # [10, 20, 30, 40, 50, 60, 70, 80]

# Tuple-o extend kora jay
# num2_tuple = (90, 100)
# num1.extend(num2_tuple)
# print(num1)  # [..., 80, 90, 100]

#index(value, start, end)
# num1 = [10, 20, 30, 40, 40]
# print(num1.index(40))       # 3 (prothom 40-er index)
# print(num1.index(40, 2))    # 3 (index 2 theke khuje prothom 40-er index)
# print(num1.index(40, 2, 5)) # 3 (index 2-er moddhe)


#count(value)
# num = [40, 50, 40, 20, 30, 70, 40]
# print(num.count(40))  # 3



# num = [40, 50, 40, 20, 30, 70]

# print(len(num))  # 6 -> List-e mot koyta item ache
# print(max(num))  # 70 -> Sobcheye boro value
# print(min(num))  # 20 -> Sobcheye choto value


