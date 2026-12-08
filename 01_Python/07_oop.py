# To define a blueprint for creating objects
    # use class and __init__ constructor
class Student:
    # Class attribute (shared by all instances)
    program = "AIML"

    def __init__(self, name, score):
        # Instance attributes (unique to each object)
        self.name = name
        self.score = score

    def display(self):
        print(f"{self.name} ({self.program}) → Score: {self.score}")

s1 = Student("Alice", 90)
s2 = Student("Bob", 82)

s1.display()
s2.display()
print()
    # Output :
    # Alice (AIML) → Score: 90
    # Bob (AIML) → Score: 82


# To customize how an object is printed
    # define __str__()
class Model:
    def __init__(self, name, accuracy):
        self.name = name
        self.accuracy = accuracy

    def __str__(self):
        return f"Model(name={self.name}, accuracy={self.accuracy})"

m = Model("RandomForest", 0.92)

print(m, "\n")
    # Output : Model(name=RandomForest, accuracy=0.92)


# Inheritance — reuse and extend a parent class
    # use class Child(Parent) and super()
class Person:
    def __init__(self, name):
        self.name = name

    def role(self):
        return "Person"

class Researcher(Person):
    def __init__(self, name, field):
        super().__init__(name)
        self.field = field

    def role(self):
        return f"Researcher in {self.field}"

r = Researcher("Charlie", "Deep Learning")

print(r.name, "→", r.role(), "\n")
    # Output : Charlie → Researcher in Deep Learning


# Polymorphism — same method name behaves differently per class
    # each subclass overrides the shared method
class LinearModel:
    def predict(self):
        return "Predicting continuous value"

class ClassifierModel:
    def predict(self):
        return "Predicting class label"

models = [LinearModel(), ClassifierModel()]

for model in models:
    print(model.predict())
print()
    # Output :
    # Predicting continuous value
    # Predicting class label


# Encapsulation — protect internal data
    # use _protected or __private attributes with @property
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

acc = BankAccount(1000)
acc.deposit(500)

print("Balance :", acc.balance, "\n")
    # Output : Balance : 1500


# Class methods and static methods
    # @classmethod receives cls; @staticmethod receives no implicit self/cls
class MathTools:
    version = "1.0"

    @classmethod
    def get_version(cls):
        return cls.version

    @staticmethod
    def square(x):
        return x * x

print(MathTools.get_version(), MathTools.square(7), "\n")
    # Output : 1.0 49
