# src/nonemergency/calc_a.py
import streamlit as st


def render() -> None:
    with st.container(border=True):
        st.subheader("Non-Emergency Calculator A (Template)")
        st.caption("Sample baseline and adjustment calculation")

        baseline = st.number_input(
            "Baseline value", min_value=0.0, value=100.0, step=10.0
        )
        adjustment_pct = st.number_input("Adjustment (%)", value=10.0, step=1.0)

        final_value = baseline * (1.0 + adjustment_pct / 100.0)
        st.metric(label="Calculated Value", value=f"{final_value:.2f}")
