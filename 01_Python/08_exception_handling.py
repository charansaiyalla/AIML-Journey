# To prevent crashes when an error occurs
    # use try and except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero", "\n")
    # Output : Error: Cannot divide by zero


# To handle multiple specific exception types
    # use multiple except blocks
values = ["25", "abc"]

for val in values:
    try:
        num = int(val)
        print("Converted :", num)
    except ValueError:
        print("Invalid integer :", val)
print()
    # Output :
    # Converted : 25
    # Invalid integer : abc


# To catch multiple exceptions in one block
    # pass a tuple of exception types
data = {"a": 10}

try:
    print(data["b"] + 5)
except (KeyError, TypeError) as err:
    print("Handled error :", type(err).__name__, err, "\n")
    # Output : Handled error : KeyError 'b'


# To run code only when no exception occurred
    # use the else block
try:
    num = int("42")
except ValueError:
    print("Conversion failed")
else:
    print("Conversion succeeded :", num, "\n")
    # Output : Conversion succeeded : 42


# To run cleanup code whether an error occurred or not
    # use the finally block
try:
    x = 10 / 2
    print("Result :", x)
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Cleanup completed", "\n")
    # Output :
    # Result : 5.0
    # Cleanup completed


# To trigger an exception intentionally
    # use raise
def set_learning_rate(lr):
    if lr <= 0:
        raise ValueError("Learning rate must be positive")
    return lr

try:
    set_learning_rate(-0.1)
except ValueError as e:
    print("Raised :", e, "\n")
    # Output : Raised : Learning rate must be positive


# Custom exception class
    # inherit from Exception
class InvalidScoreError(Exception):
    pass

def validate_score(score):
    if not 0 <= score <= 100:
        raise InvalidScoreError(f"Score {score} out of range 0-100")
    return score

try:
    validate_score(120)
except InvalidScoreError as e:
    print("Custom Error :", e, "\n")
    # Output : Custom Error : Score 120 out of range 0-100
