import streamlit as st
st.title('my first streamlit app')

name = st.text_input('Enter your name')
mobileno = st.text_input('Enter your mobile number')
address = st.text_input('Enter your addres')

if st.button('Submit'):
    st.success('Registered')
    st.write(name,mobileno,address)
