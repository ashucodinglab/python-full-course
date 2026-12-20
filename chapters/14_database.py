# 14.1 Why a Database

# 14.2 Create a table
import sqlite3

db = sqlite3.connect("practice.db")
db.execute("""CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY, name TEXT, cents INTEGER)""")
#print("The table is ready")

# 14.3 Money as whole cents
"""
cents = round(4.50 * 100)
print(cents)
print(cents / 100)
"""

# 14.4 Insert, the safe way
"""
name = "Coffee'); DROP TABLE transactions;--"
db.execute("INSERT INTO transactions (name, cents) VALUES (?, ?)",
           (name, 450))
db.execute("INSERT INTO transactions (name, cents) VALUES (?, ?)",
           ("Bus", 300))
db.commit()
print("Saved")
"""

# 14.5 Read everything back
"""
for id, name, cents in db.execute("SELECT id, name, cents FROM transactions"): 
    print(id, name, cents / 100)
"""

# 14.6 Delete one record
db.execute("DELETE FROM transactions WHERE id = ?", (1,))
db.commit()
print(db.execute("SELECT COUNT(*) FROM transactions").fetchone())
