import streamlit as st

st.set_page_config(page_title="Chai Taste Poll", page_icon="🍵", layout="wide")

st.title(" Chai Taste Poll")

# Initialize session state for votes
if "masala_votes" not in st.session_state:
    st.session_state.masala_votes = 0
if "tulsi_votes" not in st.session_state:
    st.session_state.tulsi_votes = 0

col1, col2 = st.columns(2)

with col1:
    st.header("Masala Chai")
    st.image(
        "https://sp.yimg.com/ib/th/id/OIP.-zUzTPCRni9FfsOF4EuS7AHaLI?pid=Api&w=148&h=148&c=7&dpr=2&rs=1",
        width=200,
    )
    if st.button("Vote Masala Chai"):
        st.session_state.masala_votes += 1
        st.success(" Thank you for voting Masala Chai!")

with col2:
    st.header("Tulsi Chai")
    st.image(
        "https://up.yimg.com/ib/th/id/OIP.b0x46EXmJMZIsf51kPv0RwHaFj?pid=Api&rs=1&c=1&qlt=95&w=160&h=119",
        width=200,
    )
    if st.button("Vote Tulsi Chai"):
        st.session_state.tulsi_votes += 1
        st.success(" Thank you for voting Tulsi Chai!")

# Show poll results
st.subheader(" Live Poll Results")
st.progress(st.session_state.masala_votes + st.session_state.tulsi_votes)
st.write(f"Masala Chai: **{st.session_state.masala_votes} votes**")
st.write(f"Tulsi Chai: **{st.session_state.tulsi_votes} votes**")

# Sidebar for user input
st.sidebar.header(" Place Your Order")
name = st.sidebar.text_input("Enter your name:")
tea = st.sidebar.selectbox("Choose your chai:", ["Masala Chai", "Tulsi Chai"])

if name and tea:
    st.sidebar.success(f"Welcome {name}! Your {tea} is getting ready ")

# Expander for chai-making instructions
with st.expander(" Show Chai Making Instructions"):
    st.markdown(
        """
        1. Boil water with tea leaves 🍂  
        2. Add milk and spices 🥛🌿  
        3. Simmer well and serve hot 🔥☕  
        """
    )

# Footer note
st.markdown("### Welcome to Chai App ")
st.markdown("> *Great ideas begin with great chai!*")
