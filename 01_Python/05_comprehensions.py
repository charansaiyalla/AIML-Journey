# To create a new list from an existing iterable in one line
    # use list comprehension: [expression for item in iterable]
numbers = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in numbers]

print(squares, "\n")
    # Output : [1, 4, 9, 16, 25]


# To filter items while building a list
    # add an if condition at the end
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
evens = [n for n in numbers if n % 2 == 0]

print(evens, "\n")
    # Output : [2, 4, 6, 8]


# To apply an if-else transformation inside a list comprehension
    # place if-else before the for keyword
numbers = [1, 2, 3, 4, 5]
labels = ["Even" if n % 2 == 0 else "Odd" for n in numbers]

print(labels, "\n")
    # Output : ['Odd', 'Even', 'Odd', 'Even', 'Odd']


# To transform strings using list comprehension
    # apply string methods to each element
words = ["python", "numpy", "pandas"]
upper_words = [w.upper() for w in words]

print(upper_words, "\n")
    # Output : ['PYTHON', 'NUMPY', 'PANDAS']


# Nested list comprehension (flattening a 2D list)
    # iterate outer list then inner list
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

flat = [val for row in matrix for val in row]

print(flat, "\n")
    # Output : [1, 2, 3, 4, 5, 6]


# To build a dictionary in one line
    # use dictionary comprehension: {key: value for item in iterable}
numbers = [1, 2, 3, 4]
square_map = {n: n ** 2 for n in numbers}

print(square_map, "\n")
    # Output : {1: 1, 2: 4, 3: 9, 4: 16}


# To filter entries in a dictionary comprehension
    # add an if condition at the end
scores = {"Alice": 85, "Bob": 52, "Charlie": 91, "David": 68}
passed = {name: score for name, score in scores.items() if score >= 70}

print(passed, "\n")
    # Output : {'Alice': 85, 'Charlie': 91}


# To swap keys and values in a dictionary
    # use dictionary comprehension on .items()
codes = {"A": 1, "B": 2, "C": 3}
reversed_codes = {value: key for key, value in codes.items()}

print(reversed_codes, "\n")
    # Output : {1: 'A', 2: 'B', 3: 'C'}


# To combine two lists into a dictionary
    # use zip() inside a dictionary comprehension
subjects = ["Math", "Physics", "Chemistry"]
marks = [88, 92, 79]

report = {sub: mark for sub, mark in zip(subjects, marks)}

print(report, "\n")
    # Output : {'Math': 88, 'Physics': 92, 'Chemistry': 79}


# Set comprehension
    # use {} without key:value to collect unique transformed values
nums = [1, 2, 2, 3, 3, 4]
unique_squares = {n ** 2 for n in nums}

print(sorted(unique_squares), "\n")
    # Output : [1, 4, 9, 16]
