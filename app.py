import streamlit as st

st.title("Hello World!")
st.write("My first Streamlit app on Cloud Run")
name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")
