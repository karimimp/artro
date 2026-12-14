# src/nonemergency/calc_b.py
import streamlit as st


def render() -> None:
    with st.container(border=True):
        st.subheader("Non-Emergency Calculator B (Template)")
        st.caption("Sample weighted average calculation")

        score_1 = st.number_input(
            "Metric 1 score", min_value=0.0, max_value=100.0, value=80.0, step=1.0
        )
        score_2 = st.number_input(
            "Metric 2 score", min_value=0.0, max_value=100.0, value=60.0, step=1.0
        )
        weight_1 = st.slider(
            "Metric 1 weight", min_value=0.0, max_value=1.0, value=0.6, step=0.1
        )

        weighted_score = (score_1 * weight_1) + (score_2 * (1.0 - weight_1))
        st.info(f"Weighted Score: {weighted_score:.2f} / 100.00")
