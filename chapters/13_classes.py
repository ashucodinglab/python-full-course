# 13.1 Why classes?
from abc import ABC, abstractmethod

# 13.2 The first class
class Transaction(ABC):
    def __init__(self, name, amount):
        self.name = name 
        self.amount = amount 

    # how the object looks as text
    def __str__(self):
        return f"{self.name}: ${self.amount:.2f}"

    # a child without effect cannot create objects
    @abstractmethod
    def effect(self):
        pass

"""
coffee = Transaction("Coffee", 4.5)
bus = Transaction("Bus", 3)
print(coffee.name, coffee.amount)
print(bus.name, bus.amount)
"""

# 13.3 Methods and a nice print
# print(Transaction("Coffee", 4.5))

# 13.4 Idea 1: encapsulation
"""
class Wallet:
    def __init__(self):
        self._balance = 0
    
    # the only way to add money
    def add(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be above zero")
        self._balance += amount 

    # the only way to read it
    def get_balance(self):
        return self._balance


wallet = Wallet()
wallet.add(100)
wallet.add(50)
print(wallet.get_balance())
try:
    wallet.add(-20)
except ValueError as error:
    print(error)
"""

# 13.5 Idea 2: Inheritance
"""
class Expense(Transaction):
    pass

class Income(Transaction):
    pass

print(Expense("Coffee", 4.5))
print(Income("Salary", 2000))
print(Expense("Bus", 3), Expense)
"""

# 13.6 Idea 3: Polymorphism
"""
class Expense(Transaction):
    def effect(self):
        return -self.amount

class Income(Transaction):
    def effect(self):
        return self.amount
    
items = [Income("Salary", 2000), Expense("Rent", 800)]
for item in items:
    print(item, item.effect())

# the balance in one line
print(sum(item.effect() for item in items))
"""

# 13.7 Idea 4: abstraction
"""
try: 
    Transaction("Something", 10)
except TypeError as error:
    print(error)
"""

# 13.8 The balance with our own module
"""
from models import Expense, Income 

items = [Income("Salary", 2000), Expense("Rent", 800), Expense("Coffee", 4.5)]
print(sum(item.effect() for item in items))
"""


class Expense(Transaction):
    def effect(self):
        return -self.amount

class Subscription(Expense):
    def __init__(self, name, amount, every):
        # 13.9 super(): use the init of parent (ask the parent for help)
        super().__init__(name, amount)
        self.every = every

    # 13.10 Instance, static and class methods  
    # an instance method: works with self
    def label(self):
        return f"{self.name} every {self.every}"

    # a static method: needs no object at all 
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0 

    # a class method: builds a new object from a text
    @classmethod
    def from_text(cls, text):
        name, amount, every = text.split(",")
        return cls(name, float(amount), every)

"""
music = Subscription("Music", 9.99, "month")
print(music.name, music.amount, music.every)
print(music.effect())
"""

# 13.10b The three kinds of methods 
cloud = Subscription.from_text("Cloud, 2.5, month")
print(cloud.label())
print(Subscription.is_valid_amount(-3))
