from pathlib import Path
import sys

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.anesthesia import maintenance, premed_induction

st.set_page_config(page_title="Anesthesia Calculators", layout="centered")
st.title("Anesthesia Calculators")

calculators = {
    "Premed and induction": premed_induction.render,
    "Maintenance": maintenance.render,
}

selected_name = st.selectbox("Choose a calculator", list(calculators.keys()))
st.divider()
calculators[selected_name]()
