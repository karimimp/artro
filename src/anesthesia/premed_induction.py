import streamlit as st
import pandas as pd

SPECIES_KEY = "premed_induction_species"


def _set_species(species: str) -> None:
    st.session_state[SPECIES_KEY] = species


def render() -> None:
    with st.container(border=True):
        st.subheader("Premed and Induction")
        if SPECIES_KEY not in st.session_state:
            st.session_state[SPECIES_KEY] = "Dog"

        st.write("Patient species")
        dog_column, cat_column = st.columns(2)
        with dog_column:
            st.button(
                "Dog",
                key="premed_induction_dog",
                type="primary"
                if st.session_state[SPECIES_KEY] == "Dog"
                else "secondary",
                on_click=_set_species,
                args=("Dog",),
                use_container_width=True,
            )
        with cat_column:
            st.button(
                "Cat",
                key="premed_induction_cat",
                type="primary"
                if st.session_state[SPECIES_KEY] == "Cat"
                else "secondary",
                on_click=_set_species,
                args=("Cat",),
                use_container_width=True,
            )

        if st.session_state[SPECIES_KEY] == "Dog":
            body_weight = st.number_input("Body weight (kg)", min_value=0.0, value=100.0, step=0.1)
            st.caption("Premed")
            Dexmedetomidine = 0.005*body_weight/0.5 
            dose_table = pd.DataFrame(
                {
                    "Drug": ["Dexmedetomidine [0.5 mg/ml]"],
                    "Dosage": ["0.005 mg/kg"],
                    "Answer": [f"{Dexmedetomidine:.2f} ml"],
                }
            )
            styled_dose_table = dose_table.style.set_properties(
                subset=["Drug", "Answer"],
                **{
                    "background-color": "#dbeafe",
                    "color": "#1e3a8a",
                },
            )
            st.table(styled_dose_table)
            st.caption("Induction")
            
            st.caption("Reversal")

            
        else:
            st.write("hello")
