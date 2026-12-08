# ============================================================
# EXERCISE 1 — Variables, Data Types & Type Casting
# ============================================================
#
# Question:
# Given raw values:
# name = "Alice", age_str = "21", gpa_str = "3.85"
#
# Convert age_str to int and gpa_str to float.
# Print each value along with its type.


# Solution:

name = "Alice"
age = int("21")
gpa = float("3.85")

print("Name :", name, "|", type(name))
print("Age :", age, "|", type(age))
print("GPA :", gpa, "|", type(gpa), "\n")

# Output :
# Name : Alice | <class 'str'>
# Age : 21 | <class 'int'>
# GPA : 3.85 | <class 'float'>


# ============================================================
# EXERCISE 2 — Conditions & Loops
# ============================================================
#
# Question:
# Given numbers from 1 to 15:
# - count how many are even
# - count how many are divisible by 3
# - calculate the sum of odd numbers


# Solution:

even_count = 0
div_by_3_count = 0
odd_sum = 0

for num in range(1, 16):
    if num % 2 == 0:
        even_count += 1
    else:
        odd_sum += num

    if num % 3 == 0:
        div_by_3_count += 1

print("Even count :", even_count)
print("Divisible by 3 :", div_by_3_count)
print("Sum of odd numbers :", odd_sum, "\n")

# Output :
# Even count : 7
# Divisible by 3 : 5
# Sum of odd numbers : 64


# ============================================================
# EXERCISE 3 — Functions & Arguments
# ============================================================
#
# Question:
# Write a function calculate_average(*scores, precision=2)
# that accepts any number of scores and returns the rounded average.
# Return 0 if no scores are provided.


# Solution:

def calculate_average(*scores, precision=2):
    if not scores:
        return 0
    return round(sum(scores) / len(scores), precision)

print("Average (3 scores) :", calculate_average(80, 90, 85))
print("Average (empty) :", calculate_average(), "\n")

# Output :
# Average (3 scores) : 85.0
# Average (empty) : 0


# ============================================================
# EXERCISE 4 — Lists, Tuples, Sets & Dictionaries
# ============================================================
#
# Question:
# Given a list of tags:
# ["python", "ai", "ml", "python", "data", "ai"]
#
# 1. Remove duplicates while keeping a sorted list
# 2. Count the frequency of each tag in a dictionary


# Solution:

tags = ["python", "ai", "ml", "python", "data", "ai"]

# Unique sorted tags using set()
unique_tags = sorted(set(tags))

# Frequency count using a dictionary
freq = {}
for tag in tags:
    freq[tag] = freq.get(tag, 0) + 1

print("Unique tags :", unique_tags)
print("Frequencies :", freq, "\n")

# Output :
# Unique tags : ['ai', 'data', 'ml', 'python']
# Frequencies : {'python': 2, 'ai': 2, 'ml': 1, 'data': 1}


# ============================================================
# EXERCISE 5 — List & Dictionary Comprehensions
# ============================================================
#
# Question:
# Given scores = {"Alice": 85, "Bob": 58, "Charlie": 92, "Diana": 74}
#
# 1. Create a list of squared numbers from 1 to 6 that are even
# 2. Create a dictionary of students who scored 75 or above


# Solution:

even_squares = [n ** 2 for n in range(1, 7) if n % 2 == 0]
scores = {"Alice": 85, "Bob": 58, "Charlie": 92, "Diana": 74}
top_students = {name: mark for name, mark in scores.items() if mark >= 75}

print("Even squares :", even_squares)
print("Top students :", top_students, "\n")

# Output :
# Even squares : [4, 16, 36]
# Top students : {'Alice': 85, 'Charlie': 92}


# ============================================================
# EXERCISE 6 — String Manipulation
# ============================================================
#
# Question:
# Clean the messy string "   python, numpy, pandas, ml   ":
# - strip outer whitespace
# - convert to lowercase
# - split into a clean list of stripped items
# - check if it is a palindrome on "radar"


# Solution:

raw = "   Python, NumPy, Pandas, ML   "
cleaned_items = [item.strip().lower() for item in raw.strip().split(",")]

word = "radar"
is_palindrome = word == word[::-1]

print("Cleaned items :", cleaned_items)
print("Is 'radar' palindrome :", is_palindrome, "\n")

# Output :
# Cleaned items : ['python', 'numpy', 'pandas', 'ml']
# Is 'radar' palindrome : True


# ============================================================
# EXERCISE 7 — OOP in Python
# ============================================================
#
# Question:
# Create a Dataset class with:
# - name and samples attributes
# - a method add_sample(value)
# - a method summary() returning count and mean


# Solution:

class Dataset:
    def __init__(self, name, samples=None):
        self.name = name
        self.samples = list(samples) if samples is not None else []

    def add_sample(self, value):
        self.samples.append(value)

    def summary(self):
        mean_val = sum(self.samples) / len(self.samples) if self.samples else 0
        return f"{self.name} → count: {len(self.samples)}, mean: {round(mean_val, 2)}"

ds = Dataset("TrainingLoss", [0.8, 0.6, 0.5])
ds.add_sample(0.3)

print(ds.summary(), "\n")

# Output :
# TrainingLoss → count: 4, mean: 0.55


# ============================================================
# EXERCISE 8 — Exception Handling
# ============================================================
#
# Question:
# Write a safe_divide(a, b) function that:
# - returns a / b when valid
# - catches ZeroDivisionError and TypeError cleanly


# Solution:

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Inputs must be numbers"

print("10 / 2 :", safe_divide(10, 2))
print("10 / 0 :", safe_divide(10, 0))
print("10 / 'x' :", safe_divide(10, "x"), "\n")

# Output :
# 10 / 2 : 5.0
# 10 / 0 : Error: Cannot divide by zero
# 10 / 'x' : Error: Inputs must be numbers


# ============================================================
# MINI CHALLENGE — Student Score Analysis (Pure Python)
# ============================================================
#
# Question:
# Student scores:
#
#              Math    Physics    Chemistry
# Student 1     80       75          90
# Student 2     65       88          72
# Student 3     92       95          89
# Student 4     70       60          68
#
# Using pure Python:
# 1. Calculate the average of each student
# 2. Calculate the average of each subject
# 3. Find the highest and lowest score overall
# 4. Find students whose average is above 80
# 5. Find the subject with the highest average
# 6. Calculate the total marks of each student


# Solution:

subjects = ["Math", "Physics", "Chemistry"]
students = {
    "Student 1": [80, 75, 90],
    "Student 2": [65, 88, 72],
    "Student 3": [92, 95, 89],
    "Student 4": [70, 60, 68]
}

# 1. Average of each student
student_averages = {
    name: round(sum(marks) / len(marks), 2)
    for name, marks in students.items()
}
print("Average of each student :", student_averages)

# 2. Average of each subject
num_students = len(students)
subject_averages = {}
for idx, subject in enumerate(subjects):
    total = sum(marks[idx] for marks in students.values())
    subject_averages[subject] = round(total / num_students, 2)
print("Average of each subject :", subject_averages)

# 3. Highest and lowest score overall
all_scores = [mark for marks in students.values() for mark in marks]
print("Highest score :", max(all_scores))
print("Lowest score :", min(all_scores))

# 4. Students whose average is above 80
above_80 = [name for name, avg in student_averages.items() if avg > 80]
print("Students above 80 average :", above_80)

# 5. Subject with highest average
top_subject = max(subject_averages, key=subject_averages.get)
print("Subject with highest average :", top_subject)

# 6. Total marks of each student
student_totals = {name: sum(marks) for name, marks in students.items()}
print("Total marks of each student :", student_totals)

# Output :
# Average of each student : {'Student 1': 81.67, 'Student 2': 75.0, 'Student 3': 92.0, 'Student 4': 66.0}
# Average of each subject : {'Math': 76.75, 'Physics': 79.5, 'Chemistry': 79.75}
# Highest score : 95
# Lowest score : 60
# Students above 80 average : ['Student 1', 'Student 3']
# Subject with highest average : Chemistry
# Total marks of each student : {'Student 1': 245, 'Student 2': 225, 'Student 3': 276, 'Student 4': 198}
