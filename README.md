# Churn Analytics App

An interactive Streamlit web application that predicts customer churn using a Machine Learning model. This project helps businesses identify customers who are likely to leave their service so that retention strategies can be applied.

## 🚀 Features
- **User-Friendly Interface:** Built with Streamlit for a smooth UI experience.
- **Real-Time Prediction:** Enter customer details (Age, Tenure, Monthly Charges, Gender) and get instant predictions.
- **Machine Learning Powered:** Uses a pre-trained robust classifier model (`best_model.pkl`).

## 📁 Files Included
- `churn_predictor.py`: The main Streamlit web application code.
- `best_model.pkl`: Trained ML model for churn prediction.
- `scaler.pkl`: Scaler used for data normalization.
- `notebook.ipynb`: Jupyter Notebook containing data analysis and model training.
- `requirements.txt`: List of dependencies required to run the project.
- `customer_churn_data.csv`: The dataset used for training.

## 🛠️ Installation & Setup
To run this project locally, follow these steps:

1. Clone the repository or download the files.
2. Open terminal in the project folder and install dependencies:
   ```bash
   pip install -r requirements.txt
