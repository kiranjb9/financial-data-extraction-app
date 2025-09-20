import streamlit as st
import pandas as pd

from data_extractor import extract


# Title
st.title("Financial Data Extractor")

# Input box for paragraph
paragraph = st.text_area("Enter financial paragraph:")

# Button
if st.button("Extract"):
    extracted_data = extract(paragraph)

    # Create dataframe for display
    data = {
        "Measure": ["Revenue", "EPS"],
        "Estimated": [extracted_data["revenue_expected"], extracted_data["eps_expected"]],
        "Actual": [extracted_data["revenue_actual"], extracted_data["eps_actual"]]
    }

    df = pd.DataFrame(data)

    # Display table
    st.table(df)
