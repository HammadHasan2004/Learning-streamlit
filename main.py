import streamlit as st
st.title("hello my app!")

st.subheader("this is my subheader")

st.text("Welcome to my first streamlit app!")
st.write("This is a simple example of a Streamlit app.")

chai=st.selectbox("Select your favorite programming language: ", ["Python", "JavaScript", "C++", "Java"])

st.write(f"You choose: {chai}, Excellent choice!") 

st.success("This is a success message!")