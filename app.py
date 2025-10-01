import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

st.title("KNN Classifier Prediction App")

st.write("Enter the 10 feature values below to get a prediction:")

# Create 10 input fields
features = []
for i in range(1, 11):
    value = st.number_input(f"Feature {i}")
    features.append(value)

# Predict button
if st.button("Predict"):
    input_data = np.array([features])  # shape: (1, 10)
    prediction = model.predict(input_data)
    st.success(f"Predicted Class: {prediction[0]}")