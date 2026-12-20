# 15.1 Our first web page
import streamlit as st

st.title("Expense Tracker")
name = st.text_input("Name")
if st.button("Save"):
    st.success(f"Saved {name}")


# 15.2 The page forgets, session_state remembers
clicks = st.session_state.get("clicks", 0)
if st.button("Count"):
    clicks += 1
    st.session_state["clicks"] = clicks
st.write(clicks)

# 15.3 Columns and a form
left, right = st.columns(2)
with left:
    st.subheader("New entry")
    with st.form("entry", clear_on_submit=True):
        item = st.text_input("Item")
        sent = st.form_submit_button("Send")
with right:
    st.subheader("Last entry")
    if sent:
        st.write(item)
