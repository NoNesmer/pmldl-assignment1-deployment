# code/deployment/app/streamlit_app.py
import streamlit as st
import requests
import os

st.set_page_config(page_title="Wine Quality Predictor", page_icon="🍷", layout="centered")

st.title("🍷 Wine Quality Predictor")
api_url = os.getenv("API_URL", "http://api:8000")  # "api" is the compose service name

# Get feature order from API
try:
    meta = requests.get(f"{api_url}/").json()
    feature_order = meta.get("feature_order", [])
except Exception as e:
    st.error(f"Cannot reach API at {api_url}. Error: {e}")
    st.stop()

st.caption("Enter feature values in the exact order shown below:")
inputs = []
for feat in feature_order:
    val = st.number_input(feat, value=0.0, step=0.1, format="%.3f")
    inputs.append(val)

if st.button("Predict"):
    with st.spinner("Calling API..."):
        try:
            resp = requests.post(f"{api_url}/predict", json={"values": inputs})
            if resp.ok:
                data = resp.json()
                st.success(f"Predicted quality: **{data['prediction']:.2f}**")
            else:
                st.error(f"API error: {resp.status_code} - {resp.text}")
        except Exception as e:
            st.error(f"Could not call API: {e}")