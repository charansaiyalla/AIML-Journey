# Strings are immutable sequences of characters.
text = "Artificial Intelligence"

print(text, len(text), "\n")
    # Output : Artificial Intelligence 23


# To access characters or substrings
    # use indexing and slicing [start:stop:step]
word = "MachineLearning"

print(word[0], word[-1])
print(word[0:7])
print(word[7:])
print(word[::-1], "\n")
    # Output :
    # M g
    # Machine
    # Learning
    # gninraeLenihcaM


# To change letter casing
    # use .upper(), .lower(), .title(), .capitalize()
phrase = "python for aiml"

print(phrase.upper())
print(phrase.title())
print(phrase.capitalize(), "\n")
    # Output :
    # PYTHON FOR AIML
    # Python For Aiml
    # Python for aiml


# To remove extra whitespace from ends
    # use .strip(), .lstrip(), .rstrip()
raw = "   data science   "

print(f"'{raw.strip()}'")
print(f"'{raw.lstrip()}'")
print(f"'{raw.rstrip()}'", "\n")
    # Output :
    # 'data science'
    # 'data science   '
    # '   data science'


# To search and replace within a string
    # use .find(), .count(), .replace()
sentence = "I love Python. Python is great."

print(sentence.find("Python"))
print(sentence.count("Python"))
print(sentence.replace("Python", "NumPy"), "\n")
    # Output :
    # 7
    # 2
    # I love NumPy. NumPy is great.


# To split a string into a list and join it back
    # use .split() and .join()
csv_line = "80,75,90,85"
parts = csv_line.split(",")

print(parts)
print(" | ".join(parts), "\n")
    # Output :
    # ['80', '75', '90', '85']
    # 80 | 75 | 90 | 85


# To check string prefixes, suffixes, and character types
    # use .startswith(), .endswith(), .isdigit(), .isalpha()
filename = "dataset_01.csv"

print(filename.startswith("data"))
print(filename.endswith(".csv"))
print("12345".isdigit(), "AIML".isalpha(), "\n")
    # Output :
    # True
    # True
    # True True


# To format strings cleanly
    # use f-strings (formatted string literals)
model = "Linear Regression"
accuracy = 0.9456

print(f"Model: {model}, Accuracy: {accuracy:.2%}", "\n")
    # Output : Model: Linear Regression, Accuracy: 94.56%


# String immutability rule
    # strings cannot be modified in-place; operations return a new string
s = "hello"
new_s = "H" + s[1:]

print(s, "→", new_s, "\n")
    # Output : hello → Hello
