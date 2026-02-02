import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Basic House Price Predictor")
st.markdown("Enter the house details below to predict price.")

@st.cache_resource
def load_model():
    return joblib.load("house_price_model.pkl")

model = load_model()

st.subheader("📋 House Details")

sqft = st.number_input("Square Footage (SqFt)", min_value=500, max_value=5000, value=1500,step=100)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=10, value=3)
bathrooms = st.number_input("Number of Bathrooms", min_value=1, max_value=5, value=2)
offers = st.number_input("Number of Offers", min_value=0, max_value=10, value=2)

if st.button("🔮 Predict Price"):

    input_data = pd.DataFrame({
        "SqFt": [sqft],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Offers": [offers]
    })

    prediction = model.predict(input_data)[0]

    st.success(f"💰 Predicted House Price: $ {prediction:,.2f}")

