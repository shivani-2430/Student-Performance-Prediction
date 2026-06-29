import streamlit as st
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("student_model.pkl")

# App title
st.title("🎓 Student Performance Prediction")

st.write("Enter the student details below:")

# User inputs
study_hours = st.number_input(
    "Study Hours",
    min_value=0.0,
    step=0.5
)

attendance = st.number_input(
    "Attendance (%)",
    min_value=0.0,
    max_value=100.0,
    step=1.0
)

previous_marks = st.number_input(
    "Previous Marks",
    min_value=0.0,
    max_value=100.0,
    step=1.0
)

# Prediction button
if st.button("Predict Final Marks"):

    input_data = pd.DataFrame({
        "Studyhours": [study_hours],
        "Attendance": [attendance],
        "PreviousMarks": [previous_marks]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted Final Marks: {round(prediction[0], 2)}")