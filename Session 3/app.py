# SESSION 3 - CSV Upload & Data Display

# Tasks
# 1.
# <p>Add basic filtering to the explorer: a `selectbox` for batch (All plus the three batches), a `slider` for minimum attendance_pct (50 to 100) and a `radio` for fees_paid (All, Yes, No). Show the filtered table and a line saying 'Showing X of Y students'. Constraint: Filter with boolean masks and `.loc`, not `query()`.</p>
# 2.
# <p>Make the explorer safe for wrong files. If the uploaded CSV lacks the batch, attendance_pct or fees_paid column, show a message naming the missing columns and stop. Test with 'coaching_marks.csv' and a 5-row 'wrong_file.csv' with columns a and b, save 'good_upload.png' and 'wrong_upload.png', and push the folder to a public GitHub repo 'coaching_explorer'. Hint: `set(required) - set(df.columns)` gives the missing names.</p>
# 3.
# <p>Create 'make_coaching_data.py' that uses `np.random.seed(42)` to save 'coaching_marks.csv' for a fictional Ahmedabad coaching class: 150 rows with student_id (S001 to S150), batch (Morning, Evening or Weekend), subject (Maths, Science or English), marks (integers 0 to 100, normal with mean 62 and sd 15), attendance_pct (integers 50 to 100) and fees_paid (Yes about 80% of the time, else No). Hint: Use `.clip(0, 100)` before converting marks to integers.</p>
# 4.
# <p>Build 'coaching_explorer/app.py' with an `st.file_uploader` that accepts only CSV files. Read the upload with `pd.read_csv`, show the first rows with `head()` using the row count chosen in an `st.number_input` (5 to 50, default 10), and write the row and column counts. Show a short message until a file is uploaded. Hint: `uploaded_file` is `None` before upload, so guard with `if uploaded_file is not None`.</p>

import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Coaching Explorer", layout="wide")

st.title("Coaching Class Data Explorer")
st.caption("Ahmedabad Coaching Class")

np.random.seed(42)

n = 150

df = pd.DataFrame({
    "student_id": [f"S{i:03d}" for i in range(1, n + 1)],
    "batch": np.random.choice(["Morning", "Evening", "Weekend"], n),
    "subject": np.random.choice(["Maths", "Science", "English"], n),
    "marks": np.random.normal(62, 15, n).clip(0, 100).astype(int),
    "attendance_pct": np.random.randint(50, 101, n),
    "fees_paid": np.random.choice(["Yes", "No"], n, p=[0.8, 0.2])
})

df.to_csv("coaching_marks.csv", index=False)

wrong_df = pd.DataFrame({
    "a": [10, 20, 30, 40, 50],
    "b": [60, 70, 80, 90, 100]
})

wrong_df.to_csv("wrong_file.csv", index=False)

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    required = ["batch", "attendance_pct", "fees_paid"]

    missing = set(required) - set(df.columns)

    if missing:
        st.error("Missing Columns: " + ", ".join(sorted(missing)))
        st.stop()

    st.success("File Uploaded Successfully")

    st.header("Dataset Information")

    col1, col2 = st.columns(2)

    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])

    rows = st.number_input(
        "Number of Rows",
        min_value=5,
        max_value=50,
        value=10
    )

    st.subheader("Dataset Preview")

    st.dataframe(df.head(rows))

    st.header("Filter Students")

    col1, col2, col3 = st.columns(3)

    with col1:
        batch = st.selectbox(
            "Select Batch",
            ["All", "Morning", "Evening", "Weekend"]
        )

    with col2:
        attendance = st.slider(
            "Minimum Attendance (%)", 50, 100, 50
        )

    with col3:
        fees = st.radio(
            "Fees Paid",
            ["All", "Yes", "No"],
            horizontal=True
        )

    # Boolean Mask
    mask = df["attendance_pct"] >= attendance

    if batch != "All":
        mask = mask & (df["batch"] == batch)

    if fees != "All":
        mask = mask & (df["fees_paid"] == fees)

    # Filter Data using .loc
    filtered_df = df.loc[mask]

    st.subheader("Filtered Students")

    st.dataframe(filtered_df)

    st.write(f"Showing {len(filtered_df)} of {len(df)} students")

else:
    st.info("Please upload a CSV file.")


st.divider()
st.caption("Coaching Class Data Explorer | Session 3")