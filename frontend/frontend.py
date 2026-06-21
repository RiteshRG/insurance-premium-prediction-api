import streamlit as st
import requests

API_URL = 'http://localhost:8000/predict'

OCCUPATION_MAP = {'retired': 0,
 'unemployed': 1,
 'business_owner': 2,
 'government_job': 3,
 'software_engineer': 4,
 'data_scientist': 5,
 'sales_manager': 6,
 'teacher': 7,
 'accountant': 8,
 'bank_employee': 9,
 'marketing_manager': 10}


st.title("Insurance Premium Category Predictor")

st.markdown("Enter your details below:")

#input
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox("Are you a smoker?", options=[True, False])
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox(
"Occupation",
['retired',
 'unemployed',
 'business_owner',
 'government_job',
 'software_engineer',
 'data_scientist',
 'sales_manager',
 'teacher',
 'accountant',
 'bank_employee',
 'marketing_manager'])

if st.button("Predict Premium Category"):
    occupation_int = OCCUPATION_MAP[occupation]
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation_int }
 
    try:
     response = requests.post(API_URL, json=input_data)
     if response.status_code == 200:
      result = response.json()
      prediction = result['response']
      predicted_category = prediction['predicted_category']
      st.success(f"Predicted Insurance Premium Category: **{predicted_category}**")
     else:
      st.error(f"API Error: {response.status_code} - {response.text}")
    except requests.exceptions.ConnectionError:
     st.error("Could not connect to the FastAPI server. Make sure it run on port 8000")
