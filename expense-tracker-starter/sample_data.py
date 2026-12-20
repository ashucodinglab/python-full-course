# Ready-made file: fills an empty tracker with six months of examples

# Block 1: our own class
from tracker import Tracker

# Block 2: 28 examples, each one is a tuple with kind, name, amount, category, date
ROWS = [
    ("Income", "Salary", 4000, "Salary", "2026-12-01"),
    ("Expense", "Dinner", 24.50, "Food", "2026-12-14"),
    ("Expense", "Uber", 12.80, "Transport", "2026-12-13"),
    ("Expense", "Groceries", 220, "Food", "2026-12-10"),
    ("Expense", "Headphones", 130.80, "Shopping", "2026-12-08"),
    ("Expense", "Electricity", 121.20, "Bills", "2026-12-05"),
    ("Expense", "Train pass", 90, "Transport", "2026-12-02"),
    ("Expense", "Birthday gift", 80.70, "Other", "2026-12-01"),
    ("Expense", "Groceries", 190, "Food", "2026-11-15"),
    ("Expense", "Train tickets", 150, "Transport", "2026-11-12"),
    ("Expense", "Internet", 100, "Bills", "2026-11-03"),
    ("Expense", "Cinema", 60, "Other", "2026-11-02"),
    ("Expense", "Groceries", 130, "Food", "2026-10-18"),
    ("Expense", "Phone bill", 100, "Bills", "2026-10-06"),
    ("Expense", "Books", 60, "Other", "2026-10-05"),
    ("Expense", "Bus", 40, "Transport", "2026-10-02"),
    ("Expense", "Jacket", 150, "Shopping", "2026-09-21"),
    ("Expense", "Groceries", 101.10, "Food", "2026-09-14"),
    ("Expense", "Taxi", 75.20, "Transport", "2026-09-10"),
    ("Expense", "Concert", 73.70, "Other", "2026-09-05"),
    ("Expense", "Groceries", 80, "Food", "2026-08-16"),
    ("Expense", "Water", 60, "Bills", "2026-08-07"),
    ("Expense", "Bus", 60, "Transport", "2026-08-03"),
    ("Expense", "Gym", 50, "Other", "2026-08-01"),
    ("Expense", "Groceries", 50, "Food", "2026-07-17"),
    ("Expense", "Gym", 50, "Other", "2026-07-10"),
    ("Expense", "Phone bill", 40, "Bills", "2026-07-06"),
    ("Expense", "Bus", 40, "Transport", "2026-07-02"),
]

# Block 3: save them, but only if the tracker is still empty
tracker = Tracker()
if tracker.all():
    print("The tracker already has entries, nothing added.")
else:
    for row in ROWS:
        tracker.add(*row)
    print(f"Added {len(ROWS)} entries.")
