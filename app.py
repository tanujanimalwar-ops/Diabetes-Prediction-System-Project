import streamlit as st
import pandas as pd
import joblib

# Load Trained Model
model = joblib.load("diabetes_model.pkl")

# Page Configuration
st.set_page_config(page_title="Diabetes Prediction System", page_icon="🩺")

st.title("🩺 Diabetes Prediction System")
st.write("Enter the patient details below and click Predict.")

# Two Columns
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Female", "Male"])

    age = st.slider(
        "Age",
        min_value=1,
        max_value=100,
        value=30
    )

    hypertension = st.slider(
        "Hypertension",
        min_value=0,
        max_value=1,
        value=0
    )

    heart_disease = st.slider(
        "Heart Disease",
        min_value=0,
        max_value=1,
        value=0
    )

with col2:
    smoking_history = st.selectbox(
        "Smoking History",
        [
            "No Info",
            "Current",
            "Former",
            "Never",
            "Ever",
            "Not Current"
        ]
    )

    bmi = st.slider(
        "BMI",
        min_value=10.0,
        max_value=60.0,
        value=25.0,
        step=0.1
    )

    HbA1c_level = st.slider(
        "HbA1c Level",
        min_value=3.0,
        max_value=10.0,
        value=5.5,
        step=0.1
    )

    blood_glucose_level = st.slider(
        "Blood Glucose Level",
        min_value=50,
        max_value=300,
        value=100
    )

# Encode Input
gender = 1 if gender == "Male" else 0

smoking_map = {
    "No Info": 0,
    "Current": 1,
    "Former": 2,
    "Never": 3,
    "Ever": 4,
    "Not Current": 5
}

smoking_history = smoking_map[smoking_history]

# Predict Button
if st.button("Predict"):

    input_data = pd.DataFrame([[
        gender,
        age,
        hypertension,
        heart_disease,
        smoking_history,
        bmi,
        HbA1c_level,
        blood_glucose_level
    ]], columns=[
        "gender",
        "age",
        "hypertension",
        "heart_disease",
        "smoking_history",
        "bmi",
        "HbA1c_level",
        "blood_glucose_level"
    ])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Diabetes Detected")
    else:
        st.success("✅ No Diabetes Detected")