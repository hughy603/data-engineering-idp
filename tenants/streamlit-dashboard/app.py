import streamlit as st

st.title("Data Engineering IDP")
st.header("Streamlit Dashboard Tenant Example")

st.write(
    "This is a simple Streamlit application deployed via the generic data-product Helm chart."
)

if st.button("Click me"):
    st.balloons()
