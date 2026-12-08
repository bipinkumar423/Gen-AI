import streamlit as st
import pandas as pd
st.title("Hello, This is Title")
st.write("This is my first streamlit App.")
st.header("Welcome to Streamlit, this is header function.")
st.subheader("Welcome, this is Subheader")
st.text("This is plain text.")

st.write("Hi, My name is Bipin kumar")

# Buttons

if st.button("Click me!"):
    st.write("Button clicked.")

agree = st.checkbox("I agree")
if agree:
    st.write("You agreed!")

level = st.slider("Select a Level : ",1,10)
st.write(f"Selected Levele : {level}")


file  = st.file_uploader("Upload a File : ",type =["csv","txt"])
if file is not None:
    df = pd.read_csv(file)
    st.write(df.head())