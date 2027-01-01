student = {
    "name": "Rahim",
    "age": 20,
    "city": "Dhaka",
}

# 1. get() -> safely read a value
print("get:", student.get("name"))
print("get missing:", student.get("course", "Not set"))

# 2. values(), keys(), items() -> view values, keys, and pairs
print("values:", list(student.values()))
print("keys:", list(student.keys()))
print("items:", list(student.items()))

# 3. update() & setdefault() -> update/add entries
student.update({"age": 21, "course": "Python"})
student.setdefault("city", "Gazipur")      # "city" exists, stays "Dhaka"
student.setdefault("country", "Bangladesh")  # "country" is new, added as "Bangladesh"
print("after update & setdefault:", student)

# 4. copy() -> make a shallow copy
student_copy = student.copy()
student_copy["name"] = "Amit"
print("copy:", student_copy["name"], "| original:", student["name"])

# 5. pop() & popitem() -> remove items
print("pop:", student.pop("course"))
print("popitem:", student.popitem())  # removes last item ("country", "Bangladesh")
print("after pop & popitem:", student)

# 6. fromkeys() -> create a new dict with default values
default_student = dict.fromkeys(["name", "age", "city"], "Unknown")
print("fromkeys:", default_student)

#6.1 len()
print(len(student))

#6.2 str()
#text = str(student)
#print(text)
#print(type(text))

# 7. clear() -> remove all items
student.clear()
print("after clear:", student)

