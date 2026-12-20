# The pages of our expense tracker 
import streamlit as st 
from helpers import by_category, by_month, get_rate, money 
from looks import ICONS, bars, ring, start_page 
from models import Expense, Income 
from tracker import Tracker 

CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Other", "Salary"]

# load all entries and separate them
start_page()
tracker = Tracker()
entries = tracker.all()
expenses = [e for e in entries if isinstance(e, Expense)]
incomes = [e for e in entries if isinstance(e, Income)]

# the chosen currency, dollars at the start
symbol = st.session_state.get("symbol", "$")
rate = st.session_state.get("rate", 1)


# from cents to the chosen currency
def show(cents):
    return money(cents / 100 * rate, symbol)

# a list of entries with a delete button
def show_entries(items):
    for e in items:
        # four columns: name, date, amount, button
        name, day, amount, button = st.columns([5, 2, 2, 1])
        name.text(f"{ICONS[e.category]}  {e.name}")
        day.text(e.date)
        # green for income, red for expenses
        color = "green" if e.effect() > 0 else "red"
        amount.write(f":{color}[{show(e.effect())}]")
        if button.button("Delete", key=e.id):
            tracker.delete(e.id)
            st.rerun()

# page 1
def dashboard():
    st.title(":violet[:material/account_balance_wallet:] Expense Tracker")
    # the three cards
    spent = show(sum(e.amount for e in expenses))
    left, middle, right = st.columns(3)
    left.metric("Total Spent", spent)
    middle.metric("Total Income", show(sum(e.amount for e in incomes)))
    right.metric("Balance", show(sum(e.effect() for e in entries)))

    # the two charts
    if expenses:
        left, right = st.columns(2)
        with left:
            st.subheader("Spending by Category")
            ring(by_category(expenses), spent)
        with right:
            st.subheader("Monthly Spending")
            bars(by_month(expenses), rate)

    # the five latest entries
    st.subheader("Recent Transactions")
    show_entries(entries[:5])


# page 2
def add_expense():
    st.title("Add Expense")
    # the form sends all fields together
    with st.form("add", clear_on_submit=True):
        kind = st.radio("Type", ["Expense", "Income"], horizontal=True)
        name = st.text_input("Name")
        amount = st.number_input("Amount in dollars", 0.0, 1_000_000.0)
        category = st.selectbox("Category", CATEGORIES)
        day = st.date_input("Date")
        saved = st.form_submit_button("Save")
    # save it, or show what is wrong
    if saved:
        try:
            tracker.add(kind, name, amount, category, day)
            st.success("Saved!")
        except ValueError as error:
            st.error(error)

# page 3
def reports():
    st.title("Reports")
    # two tables with the same loop
    for title, totals in (("By category", by_category(expenses)), ("By month", by_month(expenses))):
        st.subheader(title)
        st.table({label: show(total) for label, total in totals.items()})
    st.subheader("All transactions")
    show_entries(entries)

# page 4
def settings():
    st.title("Settings")
    if st.button("Show dollars"):
        st.session_state.symbol, st.session_state.rate = "$", 1
        st.rerun()
    # ask the API for the latest rate
    if st.button("Show euros"):
        euro = get_rate("EUR")
        if euro:
            st.session_state.symbol, st.session_state.rate = "€", euro
            st.rerun()
        st.error("No rate right now, so nothing changed")
    st.write(f"Now: 1 dollar = {symbol}{rate:.4f}")

# the menu on the left 
page = st.navigation([
    st.Page(dashboard, title="Dashboard", icon=":material/home:"),
    st.Page(add_expense, title="Add Expense", icon=":material/add:"),
    st.Page(reports, title="Reports", icon=":material/bar_chart:"),
    st.Page(settings, title="Settings", icon=":material/settings:"),
])
page.run()
