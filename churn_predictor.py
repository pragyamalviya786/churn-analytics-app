import streamlit as st
import joblib
import numpy as np
import random  # A/B Testing ke liye random assign karne ke liye

# Saved scaler aur model ko load karna
scaler = joblib.load("scaler.pkl")
model = joblib.load("best_model.pkl")

# Main Title
st.title("Smart Churn Prediction & A/B Testing App")

# Input Fields users to take Data from the users
age = st.number_input("Enter age", min_value=10, max_value=100, value=30)
tenure = st.number_input("Enter Tenure", min_value=0, max_value=130, value=10)
monthlycharge = st.number_input("Enter Monthly Charge", min_value=30, max_value=150)
gender = st.selectbox("Enter the Gender", ["Male", "Female"])

# Predict Button
predictbutton = st.button("Predict & Assign Campaign!")
st.divider()

if predictbutton:
    gender_selected = 1 if gender == "Female" else 0
    X = [age, gender_selected, tenure, monthlycharge]
    X1 = np.array(X)
    X_array = scaler.transform([X1])

    # 1. Model prediction (0 ya 1)
    prediction = model.predict(X_array)[0]
    predicted = "Yes" if prediction == 1 else "No"

    # Results Display
    if predicted == "Yes":
        st.error(f"**Prediction:** This customer is likely to **CHURN** ({predicted}).")
        st.balloons()

        # ---  A/B TESTING LOGIC
        st.subheader("Live A/B Testing Campaign Allocation")

        # randomly  Divided Customers to 50-50 groups
        group = random.choice(["Group A (Control)", "Group B (Test)"])

        if group == "Group A (Control)":
            st.info("👉 **Assigned to:** **Group A**")
            st.warning(" **Retention Offer Sent:** **Standard 10% Discount Coupon**")
            st.caption("in the real world, this data goes to the database for Group A.")
        else:
            st.info("👉 **Assigned to:** **Group B**")
            st.success(
                " **Retention Offer Sent:** **1 Month Free Premium Subscription Upgrade**"
            )
            st.caption("in the real world, this data goes to the database for Group B.")

        st.caption(
            "*Note: This allocation is part of an active A/B test to see which offer retains more customers.*"
        )

    else:
        st.success(f" **Prediction:** This customer is **LOYAL** (Churn: {predicted}).")
        st.write("No retention campaign needed for this customer.")

else:
    st.write("Please enter the values and use predict button")
