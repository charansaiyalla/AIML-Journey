# ============================================================
# 1. LISTS — ordered, mutable, allows duplicates
# ============================================================

# To create and access a list
    # use square brackets []
numbers = [10, 20, 30, 40, 50]

print(numbers[0], numbers[-1], numbers[1:4], "\n")
    # Output : 10 50 [20, 30, 40]


# To modify a list
    # use index assignment, .append(), .insert(), .remove(), .pop()
fruits = ["apple", "banana", "cherry"]
fruits[1] = "mango"
fruits.append("orange")
fruits.insert(1, "grape")
removed = fruits.pop()

print(fruits, "| removed :", removed, "\n")
    # Output : ['apple', 'grape', 'mango', 'cherry'] | removed : orange


# To sort or reverse a list
    # use .sort() and .reverse()
scores = [40, 10, 50, 20, 30]
scores.sort()

print(scores)
scores.reverse()
print(scores, "\n")
    # Output :
    # [10, 20, 30, 40, 50]
    # [50, 40, 30, 20, 10]


# ============================================================
# 2. TUPLES — ordered, immutable, allows duplicates
# ============================================================

# To create and access a tuple
    # use parentheses ()
point = (10, 20, 30)

print(point[0], point[1:], "\n")
    # Output : 10 (20, 30)


# Tuple unpacking
    # assign tuple elements directly to variables
x, y, z = point

print(x, y, z, "\n")
    # Output : 10 20 30


# Immutability rule
    # tuple elements cannot be changed after creation
# point[0] = 99
    # Output : TypeError: 'tuple' object does not support item assignment


# ============================================================
# 3. SETS — unordered, mutable, no duplicates
# ============================================================

# To create a set and remove duplicates automatically
    # use curly braces {} or set()
tags = {"python", "numpy", "python", "ai"}

print(sorted(tags), "\n")
    # Output : ['ai', 'numpy', 'python']


# To add and remove items from a set
    # use .add() and .discard()
items = {1, 2, 3}
items.add(4)
items.discard(2)

print(sorted(items), "\n")
    # Output : [1, 3, 4]


# Mathematical set operations
    # union (|), intersection (&), difference (-)
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union :", sorted(a | b))
print("Intersection :", sorted(a & b))
print("Difference :", sorted(a - b), "\n")
    # Output :
    # Union : [1, 2, 3, 4, 5, 6]
    # Intersection : [3, 4]
    # Difference : [1, 2]


# ============================================================
# 4. DICTIONARIES — key-value pairs, ordered, mutable
# ============================================================

# To create and access a dictionary
    # use {key: value} and .get()
student = {
    "name": "Alice",
    "age": 22,
    "course": "AIML"
}

print(student["name"])
print(student.get("grade", "Not Assigned"), "\n")
    # Output :
    # Alice
    # Not Assigned


# To add, update, and remove dictionary entries
    # assign keys directly or use .pop()
student["age"] = 23
student["score"] = 92
removed_course = student.pop("course")

print(student, "| removed :", removed_course, "\n")
    # Output : {'name': 'Alice', 'age': 23, 'score': 92} | removed : AIML


# To loop through keys, values, and items
    # use .keys(), .values(), .items()
marks = {"Math": 85, "Physics": 90, "Chemistry": 88}

for subject, mark in marks.items():
    print(subject, "→", mark)
print()
    # Output :
    # Math → 85
    # Physics → 90
    # Chemistry → 88
