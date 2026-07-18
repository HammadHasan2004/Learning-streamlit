import streamlit as st

st.title("Chai Maker App")

if st.button("Make Chai"):
    st.success("Your Chai is ready! Enjoy your cup of Chai!")

add_masala=st.checkbox("Add Masala")

if add_masala:
    st.write("Masala added to your Chai!")  

tea_type=st.radio("Select your tea type:",[ "Green Tea", "Black Tea", "Herbal Tea"])
st.write(f"You selected: {tea_type}")

flavor=st.selectbox("Select your flavor:", ["Ginger", "Cardamom", "Cinnamon", "Mint"])
st.write(f"You selected: {flavor}") 

sugar=st.slider("Select sugar level(in teaspoons):",0,5,2)
st.write(f"You selected: {sugar} teaspoons of sugar")

cups = st.number_input("how much cups of  chai do you want to make?", min_value=1, max_value=10, value=1, step=1)
st.write(f"You selected: {cups} cups of chai")

name=st.text_input("Enter you name")

if name:
    st.write(f"hello {name}, youo chai is on the way")

dob=st.date_input("Select your date of birth")
st.write(f"you date of birth is {dob}")