# src/emergeny/calc_b.py
import streamlit as st


def render() -> None:
    with st.container(border=True):
        st.subheader("Emergency Calculator B (Template)")
        st.caption("Sample rate and duration calculation")

        flow_rate = st.number_input(
            "Rate (units/min)", min_value=0.0, value=12.0, step=1.0
        )
        duration_min = st.number_input(
            "Duration (minutes)", min_value=0.0, value=15.0, step=1.0
        )

        total_volume = flow_rate * duration_min
        st.success(f"Estimated Total: {total_volume:.2f} units")
