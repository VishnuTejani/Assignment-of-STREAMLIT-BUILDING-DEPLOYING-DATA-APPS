# SESSION 5 - ML Prediction App
# Tasks
# 1.
# <p>Add error handling: wrap model loading in `try/except FileNotFoundError` showing `st.error` and calling `st.stop()`, and block predictions with `st.error` when age_years is above 5 but km_driven is below 5,000. Test by temporarily renaming the model file. Push 'train_model.py', 'app.py' and the model to a public GitHub repo 'two_wheeler_price_app'.</p>
# 2.
# <p>In 'train_model.py', use `np.random.seed(42)` to generate 1,000 used two-wheeler listings: age_years 1 to 12, km_driven 2,000 to 90,000, engine_cc 100 to 350, owners 1 to 3, and price_inr = 90000 + 280*engine_cc - 4500*age_years - 0.35*km_driven - 3000*(owners-1) + normal noise (sd 4000). Train `RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42)` with `test_size=0.2`, print MAE and R2 (R2 should be at least 0.90) and save it with `joblib.dump` as 'two_wheeler_model.pkl'. Hint: `np.random.randint` excludes the upper bound.</p>
# 3.
# <p>Build 'two_wheeler_price_app/app.py' that loads 'two_wheeler_model.pkl' once with `@st.cache_resource` and `joblib.load`. Show an `st.form` with number_input for age_years (1 to 12) and km_driven (0 to 90,000, step 500), a selectbox for engine_cc (100, 110, 125, 150, 200, 350), a radio for owners (1, 2, 3) and an 'Estimate price' `st.form_submit_button`.</p>
# 4.
# <p>Make the form work: on submit, build a one-row `pd.DataFrame` with the same column order used in training, call `model.predict`, round to the nearest 100 and show it with `st.success` as 'Estimated price: Rs 1,13,300' style text. Check: 3 years, 15,000 km, 150 cc, 1 owner must give 100,000 to 125,000; 8 years, 60,000 km, 125 cc, 2 owners must give 55,000 to 75,000.</p>


import streamlit as st
import pandas as pd
import joblib


st.set_page_config(
    page_title="Two Wheeler Price Prediction",
    layout="centered"
)

st.title("Two Wheeler Price Prediction")

st.write("Enter your two-wheeler details to estimate its price.")

@st.cache_resource
def load_model():
    return joblib.load("two_wheeler_model.pkl")

try:
    model = load_model()

except FileNotFoundError:
    st.error("Model file not found. Please run train_model.py first.")
    st.stop()


with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        age_years = st.number_input(
            "Vehicle Age (Years)",
            min_value=1,
            max_value=12,
            value=3
        )

        engine_cc = st.selectbox(
            "Engine CC",
            [100, 110, 125, 150, 200, 350],
            index=3
        )

    with col2:

        km_driven = st.number_input(
            "Kilometers Driven",
            min_value=0,
            max_value=90000,
            value=15000,
            step=500
        )

        owners = st.radio(
            "Number of Owners",
            [1, 2, 3],
            horizontal=True
        )

    submit = st.form_submit_button(
        "Estimate price",
        use_container_width=True
    )

if submit:

    if age_years > 5 and km_driven < 5000:

        st.error(
            "Vehicles older than 5 years must have "
            "at least 5,000 km driven."
        )

    else:

        input_data = pd.DataFrame({
            "age_years": [age_years],
            "km_driven": [km_driven],
            "engine_cc": [engine_cc],
            "owners": [owners]
        })

        prediction = model.predict(input_data)[0]

        price = int(round(prediction / 100) * 100)

        price_text = str(price)

        if len(price_text) > 3:

            last_three = price_text[-3:]
            remaining = price_text[:-3]

            groups = []

            while remaining:
                groups.insert(0, remaining[-2:])
                remaining = remaining[:-2]

            price_text = ",".join(groups + [last_three])

        st.success(f"Estimated price: Rs {price_text}")