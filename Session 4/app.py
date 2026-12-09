# SESSION 4 -Data Visualization in Streamlit
# Tasks
# 1.
# <p>Install Plotly with `pip install plotly` and replace the line chart with a `plotly.express` line chart shown by `st.plotly_chart`. Add an `st.selectbox` to choose the column (units_kwh or bill_inr) and an `st.radio` to show All blocks or one block. Hovering must show month, block and value. Hint: `px.line(data, x='month', y=column, color='block')`.</p>
# 2.
# <p>Finish the dashboard with chart best practices. Rebuild the bar chart as a Plotly `px.bar` sorted from highest to lowest total units, and give both Plotly charts a title, axis labels through the `labels` argument and one fixed colour per block with `color_discrete_map`. Save 'final_dashboard.png' and push to a public GitHub repo 'society_dashboard'.</p>
# 3.
# <p>Create 'make_society_power.py' using `np.random.seed(42)` to save 'society_power.csv': 24 months from 2024-01-01 (`pd.date_range` with `freq='MS'`) for blocks A to D (96 rows) with month, block, units_kwh (block base 1,800 to 2,600, plus 300 in April to June, plus noise with sd 80) and bill_inr (units_kwh times 7.5). Build 'society_dashboard/app.py' that loads it with `@st.cache_data` and shows an `st.line_chart` with one line per block. Hint: `df.pivot(index='month', columns='block', values='units_kwh')`.</p>
# 4.
# <p>Add two native charts to the app, each under an `st.subheader`: an `st.bar_chart` of total units per block over the 24 months and an `st.area_chart` of society-wide units per month, with all blocks summed. Hint: Use `groupby('block')['units_kwh'].sum()` and `groupby('month')['units_kwh'].sum()`.</p>

import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Society Power Dashboard",
    layout="wide"
)

st.title("Society Power Consumption Dashboard")

np.random.seed(42)

months = pd.date_range(
    start="2024-01-01",
    periods=24,
    freq="MS"
)

blocks = {
    "A": 1800,
    "B": 2000,
    "C": 2300,
    "D": 2600
}

data = []

for month in months:
    for block, base in blocks.items():

        extra = 300 if month.month in [4, 5, 6] else 0

        units = round(base + extra + np.random.normal(0, 80), 2)

        bill = round(units * 7.5, 2)

        data.append([month, block, units, bill])

df = pd.DataFrame(
    data,
    columns=["month", "block", "units_kwh", "bill_inr"]
)

df.to_csv("society_power.csv", index=False)


@st.cache_data
def get_data():
    return pd.read_csv(
        "society_power.csv",
        parse_dates=["month"]
    )

df = get_data()

st.subheader("Society Power Dataset")

st.dataframe(df)

st.write("Dataset Shape:", df.shape)

line_data = df.pivot(
    index="month",
    columns="block",
    values="units_kwh"
)

block_units = df.groupby("block")["units_kwh"].sum()

monthly_units = df.groupby("month")["units_kwh"].sum()

st.sidebar.header("Chart Filters")

column = st.sidebar.selectbox(
    "Select Column",
    ["units_kwh", "bill_inr"]
)

block = st.sidebar.radio(
    "Select Block",
    ["All", "A", "B", "C", "D"]
)

if block == "All":
    filtered_df = df
else:
    filtered_df = df.loc[df["block"] == block]

colors = {
    "A": "blue",
    "B": "orange",
    "C": "green",
    "D": "red"
}

labels = {
    "month": "Month",
    "block": "Block",
    "units_kwh": "Electricity Units (kWh)",
    "bill_inr": "Electricity Bill (INR)"
}

st.subheader("Monthly Electricity Consumption")

fig_line = px.line(
    filtered_df,
    x="month",
    y=column,
    color="block",
    markers=True,
    title=f"Monthly {labels[column]} by Block",
    labels=labels,
    color_discrete_map=colors,
    hover_data=["month", "block", column]
)

st.plotly_chart(fig_line)


st.subheader("Total Electricity Units per Block")

bar_data = df.groupby(
    "block",
    as_index=False
)["units_kwh"].sum()

bar_data = bar_data.sort_values(
    by="units_kwh",
    ascending=False
)

fig_bar = px.bar(
    bar_data,
    x="block",
    y="units_kwh",
    color="block",
    title="Total Electricity Consumption by Block",
    labels=labels,
    color_discrete_map=colors,
    category_orders={
        "block": bar_data["block"].tolist()
    }
)

st.plotly_chart(fig_bar)

st.subheader("Society-wide Monthly Consumption")

st.area_chart(monthly_units)

st.caption("Society Power Dashboard | Streamlit & Plotly")