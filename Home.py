import streamlit as st

st.set_page_config(
    page_title="ArtroClinic Calculators",
    layout="centered",
)

st.title("ArtroClinic Calculators")
st.write(
    "Select a page from the sidebar to open either the **Emergency** or "
    "**Non-Emergency** calculators. Each page includes a dropdown menu to "
    "switch between calculators."
)
