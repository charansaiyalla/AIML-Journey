# To define a reusable block of code
    # use def
def greet():
    print("Hello, Python!", "\n")

greet()
    # Output : Hello, Python!


# To pass data into a function
    # use parameters and arguments
def greet_user(name):
    print("Hello,", name, "\n")

greet_user("Alice")
    # Output : Hello, Alice


# To send a result back from a function
    # use return
def add(a, b):
    return a + b

result = add(10, 20)

print(result, "\n")
    # Output : 30


# To return multiple values from a function
    # return them separated by commas (returned as a tuple)
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([10, 5, 30, 20])

print(low, high, "\n")
    # Output : 5 30


# Positional arguments
    # values are matched by parameter order
def describe_pet(animal, name):
    print(f"{name} is a {animal}", "\n")

describe_pet("dog", "Buddy")
    # Output : Buddy is a dog


# Keyword arguments
    # pass arguments using parameter=value in any order
describe_pet(name="Luna", animal="cat")
    # Output : Luna is a cat


# Default parameter values
    # provide a fallback value when an argument is omitted
def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(5, 3), "\n")
    # Output :
    # 25
    # 125


# Variable-length positional arguments
    # use *args to accept any number of positional arguments as a tuple
def total_sum(*args):
    return sum(args)

print(total_sum(1, 2, 3))
print(total_sum(10, 20, 30, 40), "\n")
    # Output :
    # 6
    # 100


# Variable-length keyword arguments
    # use **kwargs to accept any number of keyword arguments as a dictionary
def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")
    print()

print_profile(name="Alice", role="ML Engineer", level="Beginner")
    # Output :
    # name : Alice
    # role : ML Engineer
    # level : Beginner


# Combining standard, *args, and **kwargs parameters
    # order must be: positional, *args, keyword/default, **kwargs
def report(title, *scores, scale=100, **meta):
    print(title, scores, scale, meta, "\n")

report("Math", 85, 90, 95, scale=100, term="Final")
    # Output : Math (85, 90, 95) 100 {'term': 'Final'}


# Variable scope (local vs global)
    # variables inside a function are local to that function
x = 10

def show_scope():
    x = 50
    print("Inside :", x)

show_scope()
print("Outside :", x, "\n")
    # Output :
    # Inside : 50
    # Outside : 10


# Anonymous one-line functions
    # use lambda arguments: expression
square = lambda n: n * n

print(square(6), "\n")
    # Output : 36
