import os
import streamlit as st
import requests


BACKEND_URL = st.secrets.get("BACKEND_URL", "http://127.0.0.1:8001")
st.set_page_config(page_title="Model Deployment Test")

st.title("🚀 Deployment Test: FastAPI + Streamlit")
st.write("This app tests the connection between your frontend and backend.")

# Input fields
f1 = st.number_input("Enter first number", value=10.0)
f2 = st.number_input("Enter second number", value=5.0)

if st.button("Run Prediction"):
    # The data we send to the Backend
    payload = {
        "feature1": f1,
        "feature2": f2
    }
    
    try:
        # Sending request to FastAPI (running on port 8000)
       response = requests.post(f"{BACKEND_URL}/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            st.success(f"Backend responded! Result: {result['prediction']}")
            st.info(f"Status: {result['status']}")
        else:
            st.error(f"Backend error: {response.status_code}")
            
    except Exception as e:
        st.error(f"Could not connect to Backend. Is it running? Error: {e}")