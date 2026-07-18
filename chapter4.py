import streamlit as st
import pandas as pd

st.title("Chai Sales Dashboard")

file=st.file_uploader("Upload you csv file",type=["csv"])

if file:
    df=pd.read_csv(file)
    st.subheader("Data Preview") 
    st.dataframe(df)



if file:
    st.subheader("Summary statistics")
    st.write(df.describe())


if file:
    neighbour=df["neighbourhood"].unique()
    selected_neighbourhood=st.selectbox("Filter by neighbourhood",neighbour)
    filered_data=df[df["neighbourhood"]==selected_neighbourhood]
    st.dataframe(filered_data)