import streamlit as st
st.title("Hello ")
st.subheader("start with streamlit")
st.text("Welcome.....")
st.write("Choose your Fav Language")


classn = st.selectbox("Choose your class", [1,2,3,4,5,6])
lang = st.selectbox("Choose your fav programming language", ["python", "Java", "JavaScript","c","c++"])
st.write(f"so you are in class {classn} and you love {lang} programming language")

st.warning("This is a warning")
st.error("Something Wrong ")
st.info("This is Informations")

st.code("""
def greet (name):
        return f"hello{name}"
print(f"{greet(name)}")
""")

st.success("Thanks!")

