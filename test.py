import streamlit as st

st.title("My First App")
st.write("Hello Cherys!")

name = st.text_input("What's your name?")
if name:
    st.success(f"Nice to meet you, {name}!")

if st.button("Click me"):
    st.balloons()