from fastapi import FastAPI
import pandas as pd
import joblib
from datetime import timedelta

app = FastAPI(title="Sales Forecasting API")

model = joblib.load("models/xgboost_model.pkl")
features = joblib.load("models/features.pkl")
data = pd.read_csv("models/processed_texas_data.csv")

data["ds"] = pd.to_datetime(data["ds"])

@app.get("/")
def home():
    return {
        "message": "Sales Forecasting API is running",
        "endpoint": "/forecast"
    }

@app.get("/forecast")
def forecast_next_8_weeks():
    temp = data.copy()
    predictions = []

    for i in range(8):
        last_date = temp["ds"].max()
        next_date = last_date + timedelta(weeks=1)

        row = {
            "ds": next_date,
            "lag_1": temp.iloc[-1]["y"],
            "lag_2": temp.iloc[-2]["y"],
            "lag_4": temp.iloc[-4]["y"],
            "rolling_mean_4": temp.iloc[-4:]["y"].mean(),
            "month": next_date.month,
            "week": int(next_date.isocalendar().week)
        }

        X = pd.DataFrame([row])[features]
        pred = model.predict(X)[0]

        predictions.append({
            "date": str(next_date.date()),
            "predicted_sales": round(float(pred), 2)
        })

        temp = pd.concat([
            temp,
            pd.DataFrame([{"ds": next_date, "y": pred}])
        ], ignore_index=True)

    return {
        "state": "Texas",
        "model_used": "XGBoost",
        "forecast_period": "Next 8 weeks",
        "predictions": predictions
    }