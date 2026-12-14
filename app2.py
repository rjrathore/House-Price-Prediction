import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Load model
# -----------------------------
model = joblib.load("house_price_model.pkl")

# -----------------------------
# Page
# -----------------------------
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠"
)

st.title("🏠 Bengaluru House Price Prediction")

st.write("Enter the house details to estimate the price.")

# -----------------------------
# User Inputs
# -----------------------------
total_sqft = st.number_input(
    "Total Square Feet",
    min_value=300.0,
    value=1000.0,
    step=50.0
)

bhk = st.number_input(
    "BHK",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

bath = st.number_input(
    "Bathrooms",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

balcony = st.number_input(
    "Balcony",
    min_value=0,
    max_value=5,
    value=1,
    step=1
)

area_type = st.selectbox(
    "Area Type",
    [
        "Super built-up Area",
        "Built-up Area",
        "Plot Area",
        "Carpet Area"
        ]
    )

location = st.selectbox(
    "Location",
    [
        "Whitefield",
        "Electronic City",
        "HSR Layout",
        "Marathahalli",
        "Indira Nagar",
        "Yelahanka",
        "Rajaji Nagar",
        "Other"
    ]
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Price"):

    # Create dataframe with all model columns
    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=model.feature_names_in_
    )

    # Numeric features
    input_data["total_sqft"] = total_sqft
    input_data["bath"] = bath
    input_data["balcony"] = balcony
    input_data["bhk"] = bhk

    # Match the exact location and area columns used during training.
    location_feature = f"location_{location}"
    if location_feature not in input_data.columns:
        location_feature = "location_other"
    input_data[location_feature] = 1

    input_data["area_type_Super built-up  Area"] = (
        1 if area_type == "Super built-up Area" else 0
    )


    # Prediction
    prediction = model.predict(input_data)

    st.success(
        f"Estimated House Price: ₹ {prediction[0]:.2f} Lakhs"
    )
