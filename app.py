import streamlit as st
st.set_page_config(page_title="SmartBrain Explorer")
st.title("SmartBrain Explorer")
st.write("Hello! System is ready.")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file is not None:
    st.write("File uploaded:", uploaded_file.name)