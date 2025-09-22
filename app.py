import streamlit as st
import re
import pandas as pd

st.title("Medical Report Extractor")

# Input box for user to paste report
report = st.text_area("Paste medical report here:")

if report:
    # Regex patterns
    vitals_pattern = r"(BP|HR|Temp): ([\d/.]+) ?([a-zA-Z%/]+)?"
    labs_pattern = r"(\w+): (\d+\.?\d*) ([\w/^]+)"
    meds_pattern = r"([\w\s]+) (\d+\.?\d*) ([\w]+) ?([\w\s]*)"

    # Extract Vitals
    vitals_matches = re.findall(vitals_pattern, report)
    vitals = {m[0]: {"value": m[1], "unit": m[2]} for m in vitals_matches}

    # Extract Labs
    labs_matches = re.findall(labs_pattern, report)
    labs = {m[0]: {"value": m[1], "unit": m[2]} for m in labs_matches}

    # Extract Medications
    meds_matches = re.findall(meds_pattern, report)
    medications = [{"medication": m[0].strip(), "dose": m[1], "unit": m[2], "frequency": m[3].strip()} for m in meds_matches]

    # Display results
    st.subheader("Vitals")
    st.json(vitals)

    st.subheader("Labs")
    st.json(labs)

    st.subheader("Medications")
    st.json(medications)

    # Optional: display as tables
    labs_df = pd.DataFrame.from_dict(labs, orient='index').reset_index().rename(columns={'index': 'Lab'})
    meds_df = pd.DataFrame(medications)
    st.subheader("Labs Table")
    st.dataframe(labs_df)
    st.subheader("Medications Table")
    st.dataframe(meds_df)
