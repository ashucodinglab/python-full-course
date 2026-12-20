# 8.1 Create, read, change
"""
entry = {"name": "Coffee", "amount": 4.5}
print(entry["name"])

# change a value, then add a new key
entry["amount"] = 5
entry["category"] = "Food"
print(entry)
"""

# 8.2 get, in, del
entry = {"name": "Coffee", "amount": 4.5, "category": "Food"}
"""
# a safe question with a backup answer
print(entry.get("date", "no date"))
print("name" in entry)
del entry["category"]
print(entry)
"""

# 8.3 Loop over a dictionary
"""
for label, value in entry.items():
    print(label, "->", value)
"""

entries = [
    {"category": "Food", "amount":4.5},
    {"category": "Bus", "amount":3.0},
    {"category": "Food", "amount":12}
]
# 8.4 A list of dictionaries
"""
print(entries)

print(entries[0]["amount"])
for e in entries:
    print(e["category"], e["amount"])
"""



# 8.5 Sets keep every value once
"""
names = {e["category"] for e in entries}
print(sorted(names)
        )
# with a key and a colon it becomes a dictinary
prices = {"Coffee": 4.5, "Bus": 3}
print({name: price * 2 for name, price in prices.items()})

"""

# 8.6 money per category
totals = {}
for e in entries:
    category = e["category"]
    totals[category] = totals.get(category, 0) + e["amount"]
print(totals)
