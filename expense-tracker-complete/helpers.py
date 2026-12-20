# Small helpers for the expense tracker
import requests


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


def by_category(entries):
    totals = {}
    for e in entries:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return totals


# Spending per month, for the bar chart
def by_month(entries):
    totals = {}
    for e in entries:
        month = e.date[:7]
        totals[month] = totals.get(month, 0) + e.amount
    return totals


# Ask for the latest rate, None if something goes wrong
def get_rate(currency):
    url = f"https://api.frankfurter.dev/v1/latest?base=USD&symbols={currency}"
    try:
        answer = requests.get(url, timeout=5)
        answer.raise_for_status()
        rate = answer.json()["rates"][currency]

        # a useful rate is a positive, normal number
        return rate if 0 < rate < float("inf") else None 
    except (requests.RequestException, KeyError, TypeError):
        return None 


# 12.2 the guard: if __name__=="__main__"
if __name__ == "__main__":
    print(money(1234.5))
    print(money(-24.5))
