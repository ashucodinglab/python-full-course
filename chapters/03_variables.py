# 3.1 Print and comments
"""
print("Coffee", 3.5, True) # comment
Multi-line comment
Your remark
More remarks
"""

# 3.2 Variables 
"""
balance = 1000
print(balance)
balance = 950 
print(balance)
"""

# 3.3 Constants
"""
MONTHLY_BUDGET = 1500 
print(MONTHLY_BUDGET)
"""

# 3.4 Names
"""
# snake_case: small letters with underscores
total_spent = 50
# small and capital letters are not the same 
Total_spent = 99
print(total_spent, Total_spent)
"""

# 3.5 Data types
"""
print(type("Food"))
print(type(3))
print(type(3.5))
print(type(True))
print(type(None))
"""

# 3.6 f-strings: values inside a text
"""
item = "Coffee"
amount = 4.5 
print(f"{item}: ${amount:.2f}")
"""

# 3.7 Text tools
"""
note = "  coffee bar"
print(len(note))
print(note.upper())
print(note.strip())
print(note.strip().title())
print(note.replace("bar", "shop"))
print("bar" in note)
"""

# 3.8 Positions and slices
"""
date = "2026-12-16"
# the first and the last character
print(date[0])
print(date[-1])
# from the start up to position 7
print(date[:7])
"""

# 3.9 Input and conversion
"""
print("5" + "5")
print(float("5") + 5)
# everything a user types is text
price = float(input("Amount: "))
print(price + 1)
"""
