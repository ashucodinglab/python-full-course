ENTRIES = [
    {"category": "Food", "amount": 4.5},
    {"category": "Bus", "amount": 3},
    {"category": "Food", "amount": 12}
]

# 9.1 Write and call a function
"""
def greet():
    print("Welcome back!")
    print("Here are your expenses")

greet()
greet()
"""

# 9.2 Parameters and return
"""
def add_tax(amount, percent):
    return amount * (1 + percent / 100)

price = add_tax(100, 19)
print(round(price, 2))
"""

# 9.3 Default values, type hints and docstrings
'''
def money(amount: float, symbol: str = "$") -> str:
    """Turn an amount into a price text with two decimals.

    Args:
        amount (float): The amount in dollars, for example 12.5.
        symbol (str): The currency sign in front of the number.

    Returns:
        str: The price as text, for example "$12.50".
    """
    amount = round(amount, 2)
    sign = "-" if amount < 0 else ""
    return f"{sign}{symbol}{abs(amount):,.2f}"

print(money(1234.5))
print(money(-24.5))
print(money(5, symbol="€"))
'''

# 9.4 Returning two values
"""
def small_and_big(prices):
    return min(prices), max(prices)

low, high = small_and_big([4, 12, 80])
print(low, high)

# the star unpacks a tuple into separate values
lunch = (12, "€")
print(money(*lunch))
"""

# 9.5 Keyword arguments, *args and **kwargs
"""
print(money(amount=12.5, symbol="€"))

def total(*amounts):
    print(amounts)
    return sum(amounts)

print(total(4.5, 12, 3.25))


def describe(**details):
    print(details)
    for key, value in details.items():
        print(key, "->", value)

describe(name="lunch", category="Food")
"""

# 9.6 Scope
"""
def test():
    inside = 5
    return inside

print(test())
# print(inside) -> NameError
"""

# 9.7 Lambda: a tiny function without a name
"""
by_amount = sorted(ENTRIES, key=lambda e: e["amount"])
print(by_amount[-1])
"""

# 9.8 map and filter
"""
prices = [10, 25, 40]

# map changes every value 
print(list(map(lambda p: p * 2, prices)))

# filter keeps some values
print(list(filter(lambda p: p < 30, prices)))
"""

# 9.9 reduce: many values become one
"""
from functools import reduce 

prices = [10, 25, 40]
print(reduce(lambda total, p: total + p, prices, 0))
print(sum(prices))

# a small loop directly inside sum
print(sum(p * 2 for p in prices if p < 30))
"""

# 9.10 by_category as a function
"""
def by_category(entries):
    totals = {}
    for e in entries:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals

print(by_category(ENTRIES))
print(by_category([]))
"""

# 9.11 long, clear and easy to read - function names 
"""
def total_spent_in_category(entries, category):
    return by_category(entries).get(category, 0)

print(total_spent_in_category(ENTRIES, "Food"))
"""
