# 11.1 Write and read a file
"""
with open("notes.txt", "w") as file:
    file.write("Coffee,4.5\n")
    file.write("Bus,3\n")

# read it line by line
with open("notes.txt") as file:
    for line in file:
        print(line.strip())
"""

# 11.2 JSON
"""
import json 

entry = {"category": "Food", "amount": 4.5}
# dictionary to text
text = json.dumps(entry)
print(text)
# text back to a dictionary
print(json.loads(text)["amount"])
"""

# 11.3 Import and the date tool
"""
from datetime import date 

today = date.today()
print(today)
print(today.strftime("%d %b %Y"))
"""

# 11.4 Our own module
"""
from helpers import by_category, money

entry = {"category": "Food", "amount": 4.5}
print(money(1234.5))
print(by_category([entry, entry]))
"""

# 11.5 Install the 'requests' package with pip

# 11.6 What is an API

# 11.7 Our first request
"""
import requests 

url = "https://api.frankfurter.dev/v1/latest?base=USD&symbols=EUR"
answer = requests.get(url, timeout=5)
data = answer.json()
print(data)
print(data["rates"]["EUR"])
"""

# 11.8 A safe function
from helpers import get_rate 

print(get_rate("EUR"))
print(get_rate("XXX"))
