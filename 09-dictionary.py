# 1. Create a dictionary (key: value pairs)
student = {"name": "Amina", "age": 20, "grade": "A"}

# 2. Read values
print(student["name"])          # Amina (errors if key is missing)
print(student.get("gpa", 0.0))  # 0.0 (safe default if missing)

# 3. Add and update values
student["gpa"] = 3.9            # add new key
student["age"] = 21             # update existing key

# 4. Remove values
student.pop("grade")            # remove key and get its value

# 5. Check keys and loop through items
print("age" in student)         # True
for key, value in student.items():
    print(key, "->", value)



# 1. Create a dictionary where each value is a list
scores = {
    "Amina": [85, 90, 88],
    "Rafi": [78, 82, 80],
}

# 2. Access a list or a specific item inside a list
print(scores["Amina"])       # [85, 90, 88]
print(scores["Amina"][1])    # 90 (second score)

# 3. Add a new score to an existing list
scores["Rafi"].append(85)

# 4. Add a new key with a list value
scores["Sara"] = [92, 95]

# 5. Loop through keys and their lists
for student, marks in scores.items():
    print(student, "->", marks, "| Average:", sum(marks) / len(marks))

#another way to create dictionary
person = dict(
    name = "Osman",
    age = 25
)

#nested dictionary
students = {
    "student1" : {
        "name" : "osman",
        "age"  : 25
    },
    "student2" : {
        "name" : "ratan",
        "age" : 20
    },
    "student3" : {
        "name" : "rahim",
        "age" : 30
    }
}

print(students)
print(students["student1"]["name"])



score = {
    "amina" : 90,
    "rafi" : 85,
    "sara" : 95
}

if "amina" in score:
    print("found")

for value in score.values():
    print(value)

#output
# 90,85,95

for key , value in score.items():
    print(f"{key} scored {value}")

# amina scored 90
# rafi scored 85
# sara scored 95