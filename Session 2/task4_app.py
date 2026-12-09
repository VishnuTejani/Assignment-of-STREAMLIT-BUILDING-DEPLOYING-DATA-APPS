# 4.
# <p>Build a Streamlit app in 'fest_desk/app.py' for a fictional college fest you name. Add `st.text_input` for the visitor name, `st.number_input` for tickets (minimum 1, maximum 10, default 1) and `st.selectbox` for the event (Dance Night Rs 300, Hackathon Rs 200, Quiz League Rs 100, Open Mic Rs 150). Show the ticket amount with `st.write`. Constraint: No sidebar and no form yet.</p>

import streamlit as st

st.title("Campus Fest 2026")

name = st.text_input("Visitor Name")

tickets = st.number_input(
    "Number of Tickets",
    min_value=1,
    max_value=10,
    value=1
)

events = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

event = st.selectbox("Select Event", list(events.keys()))

ticket_amount = tickets * events[event]

st.write("Ticket Amount: Rs", ticket_amount)