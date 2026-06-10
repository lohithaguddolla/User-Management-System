import streamlit as st

st.title("User Management System")

if "users" not in st.session_state:
    st.session_state.users = {}

menu = ["Signup", "Login"]
choice = st.selectbox("Select Option", menu)

if choice == "Signup":
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Signup"):
        st.session_state.users[username] = password
        st.success("Signup Successful!")

if choice == "Login":
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in st.session_state.users and st.session_state.users[username] == password:
            st.success("Login Successful!")
        else:
            st.error("Login Invalid")