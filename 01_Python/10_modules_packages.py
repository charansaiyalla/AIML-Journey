# A module is any .py file containing reusable functions, classes, or variables.

# To import an entire standard library module
    # use import module_name
import math

print(math.sqrt(16), math.ceil(4.2), "\n")
    # Output : 4.0 5


# To import a module with a shorter alias
    # use import module_name as alias
import statistics as stats

data = [10, 20, 30, 40, 50]

print("Mean :", stats.mean(data), "\n")
    # Output : Mean : 30


# To import specific functions or constants from a module
    # use from module_name import item1, item2
from math import pi, pow
from datetime import date

print("Pi :", round(pi, 4))
print("2^5 :", pow(2, 5))
print("Today :", date.today(), "\n")
    # Output :
    # Pi : 3.1416
    # 2^5 : 32.0
    # Today : Current date (YYYY-MM-DD)


# To inspect all names defined inside a module
    # use dir(module_name)
import random

public_names = [name for name in dir(random) if not name.startswith("_")]

print("Sample random functions :", public_names[:5], "\n")
    # Output : Sample list of public attributes in the random module


# To check Python's module search path and loaded environment
    # use sys.path
import sys

print("Number of module search paths :", len(sys.path), "\n")
    # Output : Number of directories Python searches when importing modules


# Package Structure
    # A package is a folder containing an __init__.py file and module files.
    #
    # Example layout:
    # my_package/
    # ├── __init__.py
    # ├── preprocessing.py
    # └── metrics.py
    #
    # Importing from a package:
    # from my_package import preprocessing
    # from my_package.metrics import accuracy_score


# __name__ == "__main__" guard
    # prevents code from running automatically when a file is imported as a module
def helper():
    return "Running helper function"

if __name__ == "__main__":
    # Runs only when this file is executed directly, not when imported
    print(helper(), "\n")
    # Output : Running helper function
