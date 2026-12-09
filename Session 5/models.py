import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

np.random.seed(42)

n = 1000

df = pd.DataFrame({
    "age_years": np.random.randint(1, 13, n),
    "km_driven": np.random.randint(2000, 90001, n),
    "engine_cc": np.random.randint(100, 351, n),
    "owners": np.random.randint(1, 4, n)
})

df["price_inr"] = (
    90000
    + 280 * df["engine_cc"]
    - 4500 * df["age_years"]
    - 0.35 * df["km_driven"]
    - 3000 * (df["owners"] - 1)
    + np.random.normal(0, 4000, n)
)

df["price_inr"] = df["price_inr"].round(2)

print(df.head())
print(df.shape)


X = df.drop(columns=["price_inr"])
y = df["price_inr"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    max_depth=8,
    random_state=42
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))

joblib.dump(model, "two_wheeler_model.pkl")

print("Model Saved Successfully")