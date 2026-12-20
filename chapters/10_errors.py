# 10.1 Read an error message
# amount = float("abc") -> ValueError

# 10.2 try and except
"""
try:
    amount = float("abc")
    print(amount)
except ValueError:
    print("Please type a number")
print("The program continues")
"""

# 10.3 raise: our own error
"""
def check(amount):
    if amount <= 0:
        raise ValueError("Amount must be above zero")
    return amount

try:
    check(-5)
except ValueError as error:
    print(error)
"""
