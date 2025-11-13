"""
mlflow server \
  --backend-store-uri sqlite:///mlflow.db \
  --default-artifact-root file:/home/user/manipal/MLflow/artifacts \
  --host 0.0.0.0 --port 5000


to list:
lsof -i :5000

to kill:
kill -9 $(lsof -t -i :5000)


mlflow server \
  --backend-store-uri sqlite:///mlflow.db \
  --default-artifact-root hf://abhi20033/bengaluru-house-price-mlflow \
  --host 0.0.0.0 --port 5000

"""

import streamlit as st
import pandas as pd
import mlflow.pyfunc

st.title("🏠 House Price Predictor")

#  Connect to your MLflow server
mlflow.set_tracking_uri("http://127.0.0.1:5000")  # or your MLflow server URI

# Load the model from the registry (Staging version)
model = mlflow.pyfunc.load_model("models:/bengaluru_house_price_model/Staging")

# Streamlit form
with st.form("predict"):
    locality = st.selectbox(
        "Select Locality",
        ["Attibele", "BTM Layout", "Electronic City", "Indiranagar",
         "Jayanagar", "K R Puram", "Malleshwaram", "Marathahalli", "Yalahanka"],
        index=1
    )
    area = st.slider("Area (sqft)", 200, 5000, 565)
    rent = st.slider("Monthly Rent (₹)", 5000, 200000, 20060, step=500)
    Bedrooms = st.slider("BHK", 1, 5, 1)
    bathrooms = st.slider("Bathrooms", 1, 10, 1)
    facing = st.selectbox(
        "Facing",
        ["East", "North", "North-East", "North-West", "South", "South-East", "West"],
        index=3
    )
    parking = st.selectbox("Parking", ["Bike", "Car", "Bike and Car"])
    submitted = st.form_submit_button("Predict")

if submitted:
    X = pd.DataFrame([{
        "rent": rent,
        "area": area,
        "locality": locality,
        "BHK": Bedrooms,
        "facing": facing if facing else "Missing",
        "bathrooms": bathrooms,
        "parking": parking if parking else "Missing"
    }])
    
    # Make prediction via MLflow model
    pred = model.predict(X)[0]
    st.success(f"Predicted Price: {pred:,.2f}")

