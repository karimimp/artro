# pages/2_Non_Emergency.py
from pathlib import Path
import sys
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.nonemergency import calc_a, calc_b

st.set_page_config(page_title="Non-Emergency Calculators", layout="centered")
st.title("Non-Emergency Calculators")

calculators = {
    "Non-Emergency Calculator A": calc_a.render,
    "Non-Emergency Calculator B": calc_b.render,
}

selected_name = st.selectbox("Choose a calculator", list(calculators.keys()))
st.divider()
calculators[selected_name]()
