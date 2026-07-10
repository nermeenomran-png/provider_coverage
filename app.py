import streamlit as st

st.set_page_config(
    page_title="FMH Provider Coverage Analysis",
    page_icon="🩺",
    layout="wide"
)

st.title("FMH Provider Coverage Analysis")

st.markdown("""
Welcome to the FMH Provider Coverage Analysis Dashboard.

Use the navigation menu on the left to choose a module.

### Available modules

- Provider Distribution Map
- Census Concentration Overlay            
- Proximity Analysis
""")