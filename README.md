# 🚀 ML Churn Prediction & Live A/B Testing App

An end-to-end Machine Learning web application built with Streamlit that predicts customer churn risk and automatically deploys a live A/B test campaign for targeted retention.

---

## 📌 Project Features

* **ML Prediction:** Uses Scikit-Learn (`best_model.pkl`) to identify high-risk churn customers in real-time.
* **Automated A/B Testing:** Dynamically splits high-risk customers into a 50-50 random sample:
  * **Group A (Control):** Receives a Standard 10% Discount Coupon.
  * **Group B (Test):** Receives a 1-Month Free Premium Upgrade.
* **Production Simulation:** Tracks and logs real-time group allocations, simulating a data pipeline connected to a corporate database.

---

## 💻 Tech Stack
* **Frontend:** Streamlit
* **Machine Learning:** Scikit-Learn, NumPy, Joblib
* **Experimentation:** Python Random Module

---

## 🚀 How to Run

1. Navigate to the project directory:
   ```bash
   cd customer_churn_prediction_project
