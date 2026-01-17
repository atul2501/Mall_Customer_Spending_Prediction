import pandas as pd
import pickle
import streamlit as st

st.set_page_config(page_title="Mall Customers App")
st.header("Mall Customer Spending Prediction 🛍️")

with open("RFmodel.pkl", "rb") as f:
    model = pickle.load(f)

with st.container(border=True):
    col1, col2 = st.columns(2)

    genre = col1.selectbox("Gender", options=[0, 1], format_func=lambda x: "Male" if x == 0 else "Female")
    age = col2.number_input("Age", min_value=18, max_value=70, step=1)
    income = col1.number_input("Annual Income (k$)", min_value=10, max_value=150, step=1)

    input_values = [[genre, age, income]]

    if st.button("Predict"):
        result = model.predict(input_values)
        st.success(f"Predicted Spending Score: {int(result[0])}")
