import streamlit as st
import joblib
import numpy as np

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load the trained model
try:
    model = joblib.load("house_pred.pkl")
except FileNotFoundError:
    st.error("house_pred.pkl not found. Please run training_model.py first.")
    st.stop()

# Title
st.title("🏠 House Price Prediction")
st.write("Enter the details of the house below.")
st.divider()

# Input fields
income = st.number_input("Average Area Income", value=65000.0)
house_age = st.number_input("Average House Age", value=6.0)
rooms = st.number_input("Number of Rooms", value=7.0)
bedrooms = st.number_input("Number of Bedrooms", value=4.0)
population = st.number_input("Population", value=35000.0)

# Predict button
if st.button("Predict House Price"):
    features = np.array([[income, house_age, rooms, bedrooms, population]])
    prediction = model.predict(features)

    st.success(f"Predicted House Price: ${prediction[0]:,.2f}")

    if prediction[0] < 1_000_000:
        st.balloons()

# Sidebar
st.sidebar.title("About")
st.sidebar.write("""
This app predicts house prices using a Linear Regression model.

Features:
- Average Area Income
- Average House Age
- Number of Rooms
- Number of Bedrooms
- Population
""")