import streamlit as st
import requests

st.title(" Simple Currency Converter")

# Input fields
amount = st.number_input("Enter amount:", min_value=1.0, step=1.0)
base_currency = st.selectbox("From", ["INR", "USD", "EUR", "GBP", "JPY"])
target_currency = st.selectbox("To", ["USD", "EUR", "GBP", "JPY", "INR"])

# Conversion
if st.button("Convert"):
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if target_currency in data["rates"]:
                rate = data["rates"][target_currency]
                converted = rate * amount
                st.success(f"{amount:.2f} {base_currency} = {converted:.2f} {target_currency}")
                st.info(f"Exchange Rate: 1 {base_currency} = {rate:.4f} {target_currency}")
            else:
                st.error(f"Currency {target_currency} not available.")
        else:
            st.error("Failed to fetch exchange rates. Please try again later.")
    except Exception as e:
        st.error(f"An error occurred: {e}")
