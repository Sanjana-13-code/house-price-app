import streamlit as st

st.title("House Price Prediction App")
st.write("This is a simple Streamlit app for house price prediction.")

area = st.number_input("Enter house area (sq ft):", min_value=300)
price = area * 5000

if st.button("Predict Price"):
    st.success(f"Estimated House Price: ₹ {price}")
