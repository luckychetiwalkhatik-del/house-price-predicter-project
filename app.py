import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("housing_price_model.pkl")

st.title("🏠 Housing Price Prediction App")

st.write("Enter the details of the house below to predict its price:")

# Input fields
area = st.number_input("Area (sqft)", min_value=500, max_value=10000, step=50)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=10, step=1)
bathrooms = st.number_input("Number of Bathrooms", min_value=1, max_value=10, step=1)
stories = st.number_input("Number of Stories", min_value=1, max_value=5, step=1)
parking = st.number_input("Parking Spaces", min_value=0, max_value=5, step=1)

# Amenities (binary flags)
mainroad = st.selectbox("Main Road Access", ["No", "Yes"])
guestroom = st.selectbox("Guest Room", ["No", "Yes"])
basement = st.selectbox("Basement", ["No", "Yes"])
hotwater = st.selectbox("Hot Water Heating", ["No", "Yes"])
airconditioning = st.selectbox("Air Conditioning", ["No", "Yes"])
prefarea = st.selectbox("Preferred Area", ["No", "Yes"])

# Furnishing status
furnishing = st.selectbox("Furnishing Status", ["Semi-furnished", "Unfurnished", "Furnished"])

# Convert inputs into DataFrame
input_data = pd.DataFrame({
    "area": [area],
    "bedrooms": [bedrooms],
    "bathrooms": [bathrooms],
    "stories": [stories],
    "parking": [parking],
    "mainroad_yes": [1 if mainroad == "Yes" else 0],
    "guestroom_yes": [1 if guestroom == "Yes" else 0],
    "basement_yes": [1 if basement == "Yes" else 0],
    "hotwaterheating_yes": [1 if hotwater == "Yes" else 0],
    "airconditioning_yes": [1 if airconditioning == "Yes" else 0],
    "prefarea_yes": [1 if prefarea == "Yes" else 0],
    "furnishingstatus_semi-furnished": [1 if furnishing == "Semi-furnished" else 0],
    "furnishingstatus_unfurnished": [1 if furnishing == "Unfurnished" else 0]
})

# Prediction button
if st.button("Predict Price"):
    prediction = model.predict(input_data)[0]
    st.success(f"Predicted House Price: ₹{prediction:,.2f}")