# A variable stores a value in memory using a name.
name = "Alice"
age = 22

print(name, age, "\n")
    # Output : Alice 22


# Integer data type (int)
    # stores whole numbers without decimals
count = 10
temperature = -5

print(count, temperature, "\n")
    # Output : 10 -5


# Float data type (float)
    # stores decimal numbers
price = 99.95
pi = 3.14

print(price, pi, "\n")
    # Output : 99.95 3.14


# String data type (str)
    # stores text inside single or double quotes
language = "Python"
greeting = 'Hello'

print(greeting, language, "\n")
    # Output : Hello Python


# Boolean data type (bool)
    # stores True or False
is_active = True
has_error = False

print(is_active, has_error, "\n")
    # Output : True False


# None data type (NoneType)
    # represents the absence of a value
result = None

print(result, "\n")
    # Output : None


# To check the data type of a variable
    # use type()
x = 42
y = 3.5
z = "AIML"
flag = True

print(type(x), type(y), type(z), type(flag), "\n")
    # Output : <class 'int'> <class 'float'> <class 'str'> <class 'bool'>


# Dynamic typing
    # a variable can change its type when reassigned
value = 100
print(value, type(value))

value = "hundred"
print(value, type(value), "\n")
    # Output :
    # 100 <class 'int'>
    # hundred <class 'str'>


# To assign multiple variables in one line
    # use comma-separated assignment
a, b, c = 1, 2.5, "AI"

print(a, b, c, "\n")
    # Output : 1 2.5 AI


# To convert between data types (Type Casting)
    # use int(), float(), str(), bool()
num_str = "25"
num_int = int(num_str)
num_float = float(num_int)

print(num_int, type(num_int))
print(num_float, type(num_float), "\n")
    # Output :
    # 25 <class 'int'>
    # 25.0 <class 'float'>


# To convert numbers to strings or booleans
    # use str() and bool()
score = 95
text = str(score)

print(text, type(text))
print(bool(1), bool(0), bool(""), bool("Python"), "\n")
    # Output :
    # 95 <class 'str'>
    # True False False True


# Arithmetic operators on numeric types
    # +, -, *, /, // (floor division), % (modulus), ** (power)
a = 10
b = 3

print(a + b, a - b, a * b, a / b)
print(a // b, a % b, a ** b, "\n")
    # Output :
    # 13 7 30 3.3333333333333335
    # 3 1 1000
