# Task
# 2.
# <p>Turn 'task1_app.py' into a digital menu card for a fictional chai stall whose name you invent: a title, an `st.header` called Menu, an `st.markdown` bullet list of 6 items with prices in rupees (two items in bold), an `st.write` line with opening hours and an `st.caption` at the bottom. Constraint: Use display functions only, no input widgets yet.</p>

import streamlit as st

st.title("Chai Junction")

st.header("Menu")

st.markdown("""
- **Masala Chai - ₹20**
- **Ginger Chai - ₹25**
- Regular Chai - ₹10
- Elaichi Chai - ₹20
- Coffee - ₹30
- Bun Maska - ₹35
""")

st.write("Opening Hours: 7:00 AM to 10:00 PM")

st.caption("Fresh Chai, Fresh Mood!")