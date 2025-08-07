# ui.py

import streamlit as st
from verifier import process_legal_text

st.title("🧑‍⚖️ Legal AI Citation Verifier")
input_text = st.text_area("Paste AI-generated legal content here:")

if st.button("Verify Citations"):
    results = process_legal_text(input_text)
    for cite, valid in results:
        st.markdown(f"**{cite}** → {'✅ Valid' if valid else '❌ Hallucinated'}")
