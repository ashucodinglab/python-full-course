# The only file that talks to the database
import sqlite3
from models import Expense, Income 


class Tracker:
    # open the database and create the table
    def __init__(self, path="expenses.db"):
        self._db = sqlite3.connect(path)
        self._db.execute("""CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY, kind TEXT, name TEXT,
            cents INTEGER, category TEXT, date TEXT)""")

    # save one entry, but only if it is correct
    def add(self, kind, name, amount, category, date):
        if not name.strip():
            raise ValueError("Please type a name")
        # dollars and cents only, so 1.005 is refused
        if round(amount, 2) != amount:
            raise ValueError("Please use at most two decimals")
        # dollars become whole cents
        cents = round(amount * 100)
        if cents <= 0:
            raise ValueError("Amount must be above zero")
        self._db.execute(
            "INSERT INTO transactions (kind, name, cents, category, date) VALUES (?, ?, ?, ?, ?)",
            (kind, name.strip(), cents, category, str(date)))
        self._db.commit()

    # remove one entry by its id
    def delete(self, id):
        self._db.execute("DELETE FROM transactions WHERE id = ?",
                         (id,))
        self._db.commit()

    # give back all entries as objects with cents, the latest first
    def all(self):
        entries = []
        rows = self._db.execute(
            "SELECT id, kind, name, cents, category, date FROM transactions ORDER BY date DESC, id DESC")
        for id, kind, name, cents, category, date in rows:
            if kind == "Income":
                entries.append(Income(id, name, cents, category, date))
            else:
                entries.append(Expense(id, name, cents, category, date))
        return entries
