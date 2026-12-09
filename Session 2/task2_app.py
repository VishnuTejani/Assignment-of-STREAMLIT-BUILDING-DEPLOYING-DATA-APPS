# 2.
# <p>Add an 'Add booking' `st.button` that saves the visitor name, event and final total into a list in `st.session_state`, ignoring blank names. Below the inputs, show the saved bookings as a table with `st.write`, plus the booking count and the grand total. Hint: A button is True only on the rerun right after the click, so create `st.session_state['bookings']` once if it is missing.</p>

if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

if st.button("Add booking"):

    if name.strip() != "":

        st.session_state["bookings"].append({
            "Visitor Name": name,
            "Event": event,
            "Final Total": final_total
        })

        st.success("Booking Added Successfully")

    else:
        st.warning("Please enter visitor name")

st.header("Saved Bookings")

st.write(st.session_state["bookings"])

booking_count = len(st.session_state["bookings"])

grand_total = sum(
    booking["Final Total"]
    for booking in st.session_state["bookings"]
)

st.write("Booking Count:", booking_count)
st.write("Grand Total: Rs", grand_total)
