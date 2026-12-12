import streamlit as st
import requests

API_URL = "http://localhost:8000/predict"

st.title("Iris FLower species Predictor")
st.markdown("Enter details below:")

# Input fields
sepal_length = st.number_input("sepal_length", min_value=0.01, max_value=100.0)
sepal_width = st.number_input("sepal_width", min_value=0.01, value=65.0)
petal_length = st.number_input("petal_length", min_value=0.01, max_value=25.0)
petal_width = st.number_input("petal_width", min_value=0.01, value=10.0)


if st.button("Predict Iris Flower Species"):
    input_data = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width
    }

    try:
        response = requests.post(API_URL, json=input_data)
        result = response.json()

        if response.status_code == 200 and "predicted_species" in result:
            st.success(f"Predicted Iris Flower Species: **{result['predicted_species']}**"
    )
            

        else:
            st.error(f"API Error: {response.status_code}")
            st.write(result)

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Make sure it's running.")