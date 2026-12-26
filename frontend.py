import streamlit as st
import requests

API_URL = "https://restaurant-revenue-prediction-1-eu8p.onrender.com/predict"

st.title("Restaurant Revenue Predictor")
st.markdown("Enter the restaurant details below:")

Number_of_Customers = st.number_input("Number of Customers", min_value=1, max_value=99, value=50, step=1)
Menu_Price = st.number_input("Menu Price", min_value=0.1, value=25.0, step=0.5)
Marketing_Spend = st.number_input("Marketing Spend", min_value=0.1, value=10.0, step=0.5)
Cuisine_Type = st.selectbox(
    "Cuisine Type",
    options=["Italian", "Japanese", "American", "Mexican"]
)
Average_Customer_Spending = st.number_input("Average Customer Spending", min_value=0.1, value=30.0, step=0.5)
Promotions = st.selectbox("Promotions (0 = No, 1 = Yes)", options=[0, 1])
Reviews = st.number_input("Total Reviews", min_value=1, value=50, step=1)

if st.button("Predict Revenue"):
    input_data = {
        "Number_of_Customers": Number_of_Customers,
        "Menu_Price": Menu_Price,
        "Marketing_Spend": Marketing_Spend,
        "Cuisine_Type": Cuisine_Type,
        "Average_Customer_Spending": Average_Customer_Spending,
        "Promotions": Promotions,
        "Reviews": Reviews
    }

    try:
        response = requests.post(API_URL, json=input_data)
        if response.status_code == 200:
            result = response.json()
            st.success(f"Predicted Revenue: **{result['response']}**")
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Make sure it's running on port 8000.")
