# 7.1 for and range
"""
for day in range(1, 4):
    print("Day", day)
print("Done")
"""

# 7.2 Loop over a list
"""
items = ["Coffee", "Bus", "Dinner"]
for item in items: 
    print(item)
# enumerate adds a number
for number, item in enumerate(items, start=1):
    print(number, item)
"""

# 7.3 Adding up in a loop
"""
total = 0
for price in [4, 12, 30]:
    total += price 
    print(total)
"""

# 7.4 while loop
"""
left = 3
while left > 0: 
    print(left)
    left -= 1
print("Empty")
"""

# 7.5 break and continue
"""
for price in [4, 0, 12, -1, 30]:
    # skip this one
    if price == 0:
        continue
    # stop the loop
    if price < 0:
        break 
    print(price)
"""

# 7.6 List comprehensions
"""
prices = [4, 12, 30, 80]

# the long version
doubled = []
for p in prices:
    doubled.append(p * 2)
print(doubled)

# the short version
print([p * 2 for p in prices])
# with a filter at the end
print([p for p in prices if p > 20])
"""

# 7.7 Nested loops: a list of lists
weeks = [
    [4, 12, 30],
    [8, 5, 20],
]
print(weeks[1][0])
for number, week in enumerate(weeks, start=1):
    total = 0
    for price in week: 
        total += price
    print("Week", number, total)
