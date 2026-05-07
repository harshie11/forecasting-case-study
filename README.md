# End-to-End Sales Forecasting System

## Project Overview

This project is a production-style time series forecasting system built to predict future sales using historical state-wise sales data. The system trains multiple forecasting models, compares their performance using evaluation metrics, automatically selects the best-performing model, and exposes predictions through a FastAPI REST API.

The project was developed as part of a Data Science case study focused on forecasting sales trends and simulating a real-world backend forecasting service.

---

# Objective

The main objective of this project is to:

* Forecast future sales using historical data
* Handle trend and seasonality patterns
* Compare multiple forecasting models
* Select the best-performing model automatically
* Expose predictions through REST API endpoints
* Simulate a production-ready backend forecasting service

---

# Dataset Information

The dataset contains the following columns:

| Column   | Description       |
| -------- | ----------------- |
| State    | Name of the state |
| Date     | Sales date        |
| Total    | Total sales value |
| Category | Product category  |

The data was cleaned, transformed, and aggregated into weekly sales data for forecasting.

---

# Technologies Used

## Programming Language

* Python

## Libraries and Frameworks

* pandas
* numpy
* matplotlib
* scikit-learn
* statsmodels
* prophet
* xgboost
* fastapi
* uvicorn
* joblib

---

# Project Workflow

## 1. Data Loading

* Loaded Excel dataset using pandas
* Verified structure and columns

## 2. Data Cleaning

* Converted Date column into datetime format
* Removed missing values
* Sorted data chronologically

## 3. Feature Engineering

Created forecasting features including:

* Lag Features

  * lag_1
  * lag_2
  * lag_4

* Rolling Features

  * rolling_mean_4

* Seasonal Features

  * month
  * week number

## 4. Model Training

Implemented and compared the following forecasting models:

### Prophet

Used for trend and seasonality-based forecasting.

### ARIMA

Used as a statistical time-series baseline model.

### XGBoost

Used supervised machine learning with engineered lag and rolling features.

## 5. Model Evaluation

Models were evaluated using:

* MAE (Mean Absolute Error)
* RMSE (Root Mean Squared Error)

## 6. Best Model Selection

XGBoost achieved the lowest RMSE score and was selected as the final forecasting model.

## 7. API Development

A FastAPI backend service was developed to expose forecasting predictions through REST API endpoints.

---

# Model Performance

| Model   | Evaluation                         |
| ------- | ---------------------------------- |
| Prophet | Successfully trained and evaluated |
| ARIMA   | Successfully trained and evaluated |
| XGBoost | Best performing model              |

Final Selected Model: **XGBoost**

---

# API Endpoints

## Home Endpoint

```bash
GET /
```

Response:

```json
{
  "message": "Sales Forecasting API is running",
  "endpoint": "/forecast"
}
```

---

## Forecast Endpoint

```bash
GET /forecast
```

This endpoint predicts the next 8 weeks of sales using the trained XGBoost model.

Example Response:

```json
{
  "state": "Texas",
  "model_used": "XGBoost",
  "forecast_period": "Next 8 weeks",
  "predictions": [
    {
      "date": "2024-01-07",
      "predicted_sales": 502853024
    }
  ]
}
```

---

# Project Structure

```text
forecasting-case-study/
│
├── app/
│   └── main.py
│
├── Data/
│   └── Forecasting Case- Study.xlsx
│
├── models/
│   ├── xgboost_model.pkl
│   ├── features.pkl
│   └── processed_texas_data.csv
│
├── Notebook/
│   └── forecasting_analysis.ipynb
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation Steps

## Step 1: Clone Repository

```bash
git clone <repository-url>
```

## Step 2: Navigate to Project Folder

```bash
cd forecasting-case-study
```

## Step 3: Create Virtual Environment

```bash
python -m venv venv
```

## Step 4: Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

## Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

## Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

# Swagger API Documentation

After running the server, open:

```text
http://127.0.0.1:8000/docs
```

This provides interactive API testing using Swagger UI.

---

# Forecasting Output

The API returns:

* Predicted sales values
* Forecast dates
* Selected forecasting model
* Forecast period

---

# Key Highlights

* End-to-End Forecasting Pipeline
* Multiple Forecasting Models
* Automated Model Selection
* Feature Engineering
* FastAPI Backend Service
* Production-Style Folder Structure
* REST API Integration

---

# Future Improvements

Possible future enhancements include:

* LSTM deep learning forecasting
* Multi-state forecasting support
* Interactive dashboard using Streamlit
* Cloud deployment
* Real-time forecasting updates
* Database integration

---

# Conclusion

This project demonstrates a complete time series forecasting workflow from data preprocessing and feature engineering to model training, evaluation, and deployment using FastAPI.

The solution successfully predicts future sales trends and exposes forecasting results through REST API endpoints, simulating a real-world backend forecasting service.

---

# Author

Sri Harshitha K

B.Tech Computer Science Engineering

Data Science | Full Stack Development | AI/ML
