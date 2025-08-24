import streamlit as st
import pandas as pd

st.title("Simple CSV Dashboard")

# Upload CSV
file = st.file_uploader("Upload a CSV file", type=["csv"])

if file:
    data = pd.read_csv(file)

    # Show data
    st.subheader("Data Preview")
    st.dataframe(data)

    # Basic info
    st.subheader("Dataset Info")
    st.write("Rows:", data.shape[0])
    st.write("Columns:", data.shape[1])

    # Statistics
    st.subheader("Summary Statistics")
    st.write(data.describe())

    # Filter by label column if exists
    if "label" in data.columns:
        st.subheader("Filter by Label")
        option = st.selectbox("Choose a label", data["label"].unique())
        st.write(data[data["label"] == option])

        # Label counts chart
        st.subheader("Label Distribution")
        st.bar_chart(data["label"].value_counts())

