# 3.
# <p>Finish the desk by moving every input into `with st.sidebar:` and keeping results in the main area. Enter three bookings: Hackathon, 3, Student, 2 coupons; Dance Night, 2, Guest, 0; Quiz League, 1, Student, 5. The grand total must be Rs 1,510. Save 'three_bookings.png' and push everything to a public GitHub repo 'fest_desk_app'.</p>

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Campus Fest 2026",
    layout="wide"
)

st.title("Campus Fest 2026")
st.header("College Fest Booking Desk")

# Event Prices

events = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

# Session State

if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

# Sidebar Inputs

with st.sidebar:

    st.header("Booking Details")

    name = st.text_input("Visitor Name")

    tickets = st.number_input(
        "Number of Tickets", 1, 10, 1
    )

    event = st.selectbox(
        "Select Event", list(events.keys())
    )

    visitor_type = st.radio(
        "Visitor Type", ["Student", "Guest"]
    )

    coupons = st.slider(
        "Food Coupons", 0, 5, 0
    )

    add_booking = st.button("Add booking")

# Amount Calculation

ticket_amount = tickets * events[event]

if visitor_type == "Student":
    discount = ticket_amount * 0.10
else:
    discount = 0

coupon_amount = coupons * 40

final_total = ticket_amount - discount + coupon_amount

# Display Amount

st.subheader("Booking Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Ticket Amount", f"₹{ticket_amount:.2f}")
col2.metric("Discount", f"₹{discount:.2f}")
col3.metric("Coupon Amount", f"₹{coupon_amount:.2f}")
col4.metric("Final Total", f"₹{final_total:.2f}")

# Add Booking

if add_booking:

    if name.strip() != "":

        st.session_state["bookings"].append({
            "Visitor Name": name,
            "Event": event,
            "Final Total": final_total
        })

        st.success("Booking Added Successfully")

    else:
        st.warning("Please enter visitor name")

# Saved Bookings

st.divider()

st.header("Saved Bookings")

df = pd.DataFrame(
    st.session_state["bookings"],
    columns=["Visitor Name", "Event", "Final Total"]
)

st.write(df)

# Booking Count and Grand Total

booking_count = len(st.session_state["bookings"])

grand_total = sum(
    booking["Final Total"]
    for booking in st.session_state["bookings"]
)

col1, col2 = st.columns(2)

col1.metric("Booking Count", booking_count)
col2.metric("Grand Total", f"₹{grand_total:.2f}")

st.caption("Campus Fest 2026 | College Fest Booking Desk")
