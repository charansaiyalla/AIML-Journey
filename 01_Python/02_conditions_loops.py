# To run code based on a condition
    # use if
age = 20

if age >= 18:
    print("Eligible to vote", "\n")
    # Output : Eligible to vote


# To handle two possible outcomes
    # use if-else
score = 45

if score >= 50:
    print("Pass", "\n")
else:
    print("Fail", "\n")
    # Output : Fail


# To check multiple conditions in sequence
    # use if-elif-else
marks = 82

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "F"

print("Grade :", grade, "\n")
    # Output : Grade : B


# To combine multiple conditions
    # use logical operators: and, or, not
has_id = True
is_registered = False

print(has_id and is_registered)
print(has_id or is_registered)
print(not is_registered, "\n")
    # Output :
    # False
    # True
    # True


# Ternary conditional expression
    # write a compact one-line if-else
num = 7
label = "Even" if num % 2 == 0 else "Odd"

print(label, "\n")
    # Output : Odd


# To repeat over a sequence of items
    # use a for loop
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
print()
    # Output :
    # apple
    # banana
    # cherry


# To loop over a sequence of numbers
    # use range(start, stop, step)
for i in range(1, 6):
    print(i, end=" ")
print("\n")
    # Output : 1 2 3 4 5


# To loop with both index and value
    # use enumerate()
items = ["math", "physics", "chemistry"]

for index, subject in enumerate(items):
    print(index, subject)
print()
    # Output :
    # 0 math
    # 1 physics
    # 2 chemistry


# To repeat while a condition remains True
    # use a while loop
count = 1

while count <= 4:
    print(count, end=" ")
    count += 1
print("\n")
    # Output : 1 2 3 4


# To exit a loop early
    # use break
for i in range(1, 10):
    if i == 5:
        break
    print(i, end=" ")
print("\n")
    # Output : 1 2 3 4


# To skip the current iteration and continue
    # use continue
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")
print("\n")
    # Output : 1 2 4 5


# Nested loops
    # a loop inside another loop
for row in range(1, 3):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()
print()
    # Output :
    # (1,1) (1,2) (1,3)
    # (2,1) (2,2) (2,3)


# Loop with else block
    # else runs only if the loop finishes without break
for n in [2, 4, 6]:
    if n % 2 != 0:
        break
else:
    print("All numbers are even", "\n")
    # Output : All numbers are even
