import streamlit as st


def render() -> None:
    with st.container(border=True):
        st.subheader("Anesthesia Respiratory Calculations")
        # st.caption("Sample baseline and adjustment calculation")

        body_weight = st.number_input(
            "Body weight (kg)", min_value=0.0, value=100.0, step=0.1
        )
        tidal_volume = 10.0 * body_weight
        st.metric(label="Tidal Volume (mL)", value=f"{tidal_volume:.2f}")
        vital_breathing = (6.0 * tidal_volume) / 1000.0
        st.metric(label="Vital Breathing (L)", value=f"{vital_breathing:.2f}")
                  
        # adjustment_pct = st.number_input("Adjustment (%)", value=10.0, step=1.0)

        # adjusted_value = body_weight * (1.0 + adjustment_pct / 100.0)
        # st.metric(label="Adjusted Value", value=f"{adjusted_value:.2f}")
