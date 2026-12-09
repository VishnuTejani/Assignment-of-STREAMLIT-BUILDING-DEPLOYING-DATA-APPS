# Task
# 3.
# <p>Prove auto refresh. Add a line showing `datetime.datetime.now().strftime('%H:%M:%S')` labelled 'Last updated'. With the server still running, set the browser option to 'Always rerun', change one price and add a seventh menu item, and save without restarting. Save screenshots 'before_edit.png' and 'after_edit.png' that show different times and prices. Hint: Pressing R in the browser also reruns the app.</p>

# before
import streamlit as st
import datetime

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

st.write("Last updated:",
         datetime.datetime.now().strftime("%H:%M:%S"))

st.caption("Fresh Chai, Fresh Mood!")
