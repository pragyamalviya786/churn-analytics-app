import streamlit as st
import joblib
import numpy as np

# Saved scaler aur model ko load karna
scaler = joblib.load("scaler.pkl")
model = joblib.load("best_model.pkl")

# Main Title
st.title("Churn Prediction App")

# Input Fields users se data lene ke liye
age = st.number_input("Enter age", min_value=10, max_value=100, value=30)

tenure = st.number_input("Enter Tenure", min_value=0, max_value=130, value=10)

monthlycharge = st.number_input("Enter Monthly Charge", min_value=30, max_value=150)

gender = st.selectbox("Enter the Gender", ["Male", "Female"])

# Predict Button
predictbutton = st.button("Predict!")
st.divider()

if predictbutton:
    gender_selected = 1 if gender == "Female" else 0

    X = [age, gender_selected, tenure, monthlycharge]

    X1 = np.array(X)

    X_array = scaler.transform([X1])

    prediction = model.predict(X_array)[0]

    predicted = "Yes" if prediction == 1 else "No"
    st.balloons()

    st.write(f"Predicted: {predicted}")

else:
    st.write("Please enter the values and use predict button")
