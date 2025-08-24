import streamlit as st
from datetime import date

st.title("Hello again!")

# Button example
if st.button("Language"):
    st.success("Got it! Danke!")

# Checkbox example
add_more = st.checkbox("Add more")
if add_more:
    st.write("Added to your To-do list")

# Radio button example
prefer = st.radio("Pick your Preference:", ["Frontend Dev", "Backend Dev", "Others"])

if prefer == "Others":
    ok = st.text_input("Enter your Preference:")
    st.write(f"Selected Preference: {ok}")

# Slider example
experience = st.slider("How many years of experience", 0, 10, 2)
st.write(f"Experience: {experience} years")

# Number input example
grades = st.number_input(
    "Add last passed background marks in CGPA (exclude decimal values)",
    min_value=4,
    max_value=10,
    step=1
)
st.write(f"CGPA: {grades}")

# Date input example
dob = st.date_input("Select your Date of Birth")
st.write(f"Your Date of Birth is: {dob}")
today = date.today()
age = today.year -dob.year - ((today.month , today.day)<(dob.month, dob.day))
st.write("Your Age",age)