import streamlit as st


st.title("Chai Taste Poll")

col1,col2=st.columns(2)

with col1:
    st.header("Masala Chai")
    st.image("https://i.pinimg.com/originals/24/46/c0/2446c0d3523bc0b92effe40b53b1479c.jpg",width=300)
    vote1=st.button("Vote Masala Chai")

with col2:
    st.header("Ginger Chai")
    vote2=st.button("Vote Ginger Chai")

if vote1:
    st.success("Thans for voting Masala Chai!")
elif vote2:
    st.success("Thanks for voting Ginger Chai!")

name=st.sidebar.text_input("Enter you name")
tea=st.sidebar.selectbox("Select your favorite tea:",["Masala Chai","Ginger Chai","Green Tea","Black Tea"])

st.write(f"Welcome {name}, and your {tea} chia is getting ready!")

with st.expander("Show chai making insttructions"):
    st.write("""
             1.Boil water with tea leaves
             2: add milk and spices
             3:serve pour tea in cups
             """ )
    
st.markdown('# Welcome to Chai App')

st.markdown('> Blockquote')