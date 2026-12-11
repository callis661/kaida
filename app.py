import streamlit as st
from database import initialise_database

st.set_page_config(
    page_title="Kaida Studio",
    page_icon="🍵",
    layout="wide"
)

initialise_database()

st.title("kaida studio.")
st.caption("Internal operations & analytics")

st.header("Pop-up planner")

event = st.text_input("Event name")

days = st.number_input(
    "Number of pop-up days",
    min_value=1,
    max_value=30,
    value=1
)

daily_quantities = []

for day in range(int(days)):
    quantity = st.number_input(
        f"Day {day + 1}: Planned drinks",
        min_value=0,
        value=100,
        key=f"day_{day}"
    )
    daily_quantities.append(quantity)

total = sum(daily_quantities)

col1, col2 = st.columns(2)

col1.metric("Total planned drinks", total)
col2.metric("Estimated revenue", f"${total * 10:,.2f}")