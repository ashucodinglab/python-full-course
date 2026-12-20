# 6.1 Create, read, change
"""
prices = [4, 12, 30]
print(prices[0])
print(prices[-1])
print(len(prices))

# put a new value at position 0
prices[0] = 5
print(prices)
"""

# 6.2 Add and remove
"""
prices = [5, 12, 30]
# add at the end, then at the start
prices.append(80)
print(prices)
prices.insert(0, 2)
print(prices)

# remove by value, then take out the last one
prices.remove(12)
print(prices)
last = prices.pop()
print(last, prices)
"""

# 6.3 Slices, in, and sum
"""
prices = [2, 5, 30]
print(prices[:2])
print(30 in prices)
print(sum(prices))
"""

# 6.4 Sorting
"""
prices = [30, 5, 12]
# sorted makes a copy
print(sorted(prices))
print(sorted(prices, reverse=True))
print(prices)

# sort changes the list itself
prices.sort()
print(prices)
"""

# 6.5 Tuples
entry = ("Coffee", 4.5, "Food")
print(entry[0])

# unpacking: three values, three names
name, amount, category = entry 
print(name, amount, category)
