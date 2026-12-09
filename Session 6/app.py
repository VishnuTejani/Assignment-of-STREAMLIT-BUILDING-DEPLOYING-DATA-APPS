# SESSION 6 - Deploying Streamlit App
# Tasks
# 1.
# <p>Open your 'two_wheeler_price_app' project and make it deploy-ready: create 'requirements.txt' listing every package the app imports, one per line, and a '.gitignore' that excludes the virtual environment. Then run `python -m venv fresh_env`, install only from the file, rerun 'train_model.py' there so the model matches, and start the app. Hint: If you missed Session 5, first build 'train_model.py' and a 20-line 'app.py' that loads 'two_wheeler_model.pkl'.</p>
# 2.
# <p>Push the repo to GitHub and deploy it free on Streamlit Community Cloud: sign in with GitHub, pick the repo, branch main and file 'app.py'. Add the live URL to 'README.md'. The live app must load and give an estimate for 3 years, 15,000 km, 150 cc, 1 owner. Constraint: Use only the free plan; add no card and no other hosting site.</p>
# 3.
# <p>Break and fix the live app on purpose: delete the scikit-learn line from 'requirements.txt', push, and open the app logs after the rebuild. Save the error screen as 'deploy_error.png', then restore the line, push again and confirm the app predicts again. Hint: Use the Manage app option at the bottom right of the live app to see the logs.</p>
# 4.
# <p>Update the live app: below the estimate, show a likely range from the 10th and 90th percentiles of predictions made by every tree in `model.estimators_`, using `np.percentile`. Push to GitHub, wait for the live URL to update, and save 'live_update.png'. Hint: Call each tree with `tree.predict(X.to_numpy())` on the same one-row input.</p>


import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(
    page_title="Two Wheeler Price Prediction",
    layout="centered"
)

st.title("Two Wheeler Price Prediction")


try:
    model = joblib.load("two_wheeler_model.pkl")

except FileNotFoundError:
    st.error("Model file not found. Run train_model.py first.")
    st.stop()


age_years = st.number_input(
    "Vehicle Age (Years)", 1, 12, 3
)

km_driven = st.number_input(
    "Kilometers Driven", 2000, 90000, 15000
)

engine_cc = st.number_input(
    "Engine CC", 100, 350, 150
)

owners = st.selectbox(
    "Number of Owners", [1, 2, 3]
)


if st.button("Predict Price"):

    if age_years > 5 and km_driven < 5000:
        st.error("Invalid input: Vehicle age is above 5 years but KM driven is below 5000.")

    else:
        X = pd.DataFrame({
            "age_years": [age_years],
            "km_driven": [km_driven],
            "engine_cc": [engine_cc],
            "owners": [owners]
        })

        prediction = model.predict(X)[0]

        st.success(f"Estimated Price: ₹{prediction:,.2f}")