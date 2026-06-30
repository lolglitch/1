import streamlit as st
num1=st.number_input("num1")
num2=st.number_input("num2")
total = num1 + num2
st.write(total)