# SESSION 2 - UI Components & Inputs
#
# Tasks
# 1.
# <p>Add an `st.radio` for visitor type (Student gets 10% off, Guest pays full price) and an `st.slider` for food coupons (0 to 5, Rs 40 each). Show ticket amount, discount, coupon amount and final total in four `st.columns`. Check: Hackathon, 3 tickets, Student, 2 coupons must give a final total of Rs 620.</p>

import streamlit as st

st.title("Campus Fest 2026")

name = st.text_input("Visitor Name")

tickets = st.number_input(
    "Number of Tickets", 1, 10, 1
)

events = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

event = st.selectbox("Select Event", list(events.keys()))

visitor_type = st.radio(
    "Visitor Type", ["Student", "Guest"]
)

coupons = st.slider("Food Coupons", 0, 5, 0)

ticket_amount = tickets * events[event]

if visitor_type == "Student":
    discount = ticket_amount * 0.10
else:
    discount = 0

coupon_amount = coupons * 40

final_total = ticket_amount - discount + coupon_amount

col1, col2, col3, col4 = st.columns(4)

col1.metric("Ticket Amount", f"₹{ticket_amount:.2f}")
col2.metric("Discount", f"₹{discount:.2f}")
col3.metric("Coupon Amount", f"₹{coupon_amount:.2f}")
col4.metric("Final Total", f"₹{final_total:.2f}")