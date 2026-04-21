import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Page config
st.set_page_config(page_title="Bank NPA Predictor", layout="centered")

# Title
st.markdown("<h1 style='text-align: center;'>🏦 Bank NPA Predictor</h1>", unsafe_allow_html=True)
st.markdown("---")

# Inputs in columns
col1, col2 = st.columns(2)

with col1:
    loan = st.number_input("Loan Growth (%)", min_value=0.0)
    retail = st.number_input("Retail + Agri (%)", min_value=0.0)
    cost = st.number_input("Cost to Income (%)", min_value=0.0)

with col2:
    profit = st.number_input("Net Profit (Cr)", min_value=0.0)
    casa = st.number_input("CASA Ratio (%)", min_value=0.0)

st.markdown("---")

# Button centered
if st.button("🚀 Predict NPA"):
    data = np.array([[loan, profit, retail, casa, cost]])
    prediction = model.predict(data)[0]

    # Result styling
    if prediction < 3:
        st.success(f"✅ Low Risk NPA: {prediction:.2f}%")
    elif prediction < 5:
        st.warning(f"⚠ Moderate Risk NPA: {prediction:.2f}%")
    else:
        st.error(f"🚨 High Risk NPA: {prediction:.2f}%")