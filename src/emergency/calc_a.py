# src/emergeny/calc_a.py
import streamlit as st


def render() -> None:
    with st.container(border=True):
        st.subheader("Emergency Calculator A (Template)")
        st.caption("Sample rapid-response calculation")

        base_units = st.number_input("Base units", min_value=0.0, value=50.0, step=5.0)
        severity_factor = st.slider(
            "Severity multiplier", min_value=1.0, max_value=5.0, value=1.5, step=0.5
        )

        adjusted_output = base_units * severity_factor

        st.metric(label="Adjusted Emergency Output", value=f"{adjusted_output:.2f}")
