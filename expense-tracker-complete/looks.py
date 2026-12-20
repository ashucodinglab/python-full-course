# Ready-made file: icons, colours and the two charts. We explain it, we do not type it.

# Block 1: the tools we need
from datetime import date
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st

# Block 2: one icon per category, and the colours of the ring
ICONS = {"Food": "🍽️", "Transport": "🚕", "Bills": "🧾", "Shopping": "🛍️", "Other": "📦", "Salary": "💼"}
COLORS = ["#a855f7", "#3b82f6", "#22c55e", "#facc15", "#f472b6", "#fb923c"]


# Block 3: the title in the browser tab, and the colours from style.css
def start_page():
    st.set_page_config(page_title="Expense Tracker", page_icon=":material/account_balance_wallet:", layout="wide")
    st.html(Path(__file__).with_name("style.css"))


# Block 4: the ring, from a dictionary with cents, like {"Food": 79560, "Bills": 42120}
def ring(totals, middle):
    # sort the categories and calculate the percent of each one
    everything = sum(totals.values())
    names = sorted(totals, key=lambda name: totals[name], reverse=True)
    data = pd.DataFrame({"Category": [f"{name}  {totals[name] / everything:.0%}" for name in names],
                         "Amount": [totals[name] for name in names]})
    # draw one piece per category, then the text in the center
    colors = alt.Color("Category", sort=list(data["Category"]), title=None, scale=alt.Scale(range=COLORS))
    arcs = alt.Chart(data).mark_arc(innerRadius=70).encode(
        theta="Amount", color=colors, order=alt.Order("Amount", sort="descending"), tooltip=["Category"])
    text = alt.Chart(pd.DataFrame({"Text": [middle]})).mark_text(size=20, color="white").encode(text="Text")
    st.altair_chart((arcs + text).properties(background="transparent"), height=260)


# Block 5: the bars, from a dictionary with cents, like {"2026-11": 50000, "2026-12": 68000}
def bars(totals, rate=1):
    # the latest six months with expenses, short names like Dec 26, and cents become dollars
    months = sorted(totals)[-6:]
    data = pd.DataFrame({"Month": [date.fromisoformat(m + "-01").strftime("%b %y") for m in months],
                         "Amount": [round(totals[m] / 100 * rate, 2) for m in months]})
    # draw one purple bar per month
    chart = alt.Chart(data).mark_bar(color="#a855f7", cornerRadius=6, size=34).encode(
        x=alt.X("Month", sort=None, title=None, axis=alt.Axis(labelAngle=0)), y=alt.Y("Amount", title=None))
    st.altair_chart(chart.properties(background="transparent"), height=260)
