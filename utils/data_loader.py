import pandas as pd 
import streamlit as st
import openpyxl as op

census_sheet_id = st.secrets["census"]["census_sheet_id"]
providers_sheet_id = st.secrets["providers"]["providers_sheet_id"]
@st.cache_data
def load_sheet(sheet_id):
    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx"

    return pd.read_excel(url, sheet_name=None, engine='openpyxl')

@st.cache_data
def load_providers():
    return load_sheet(providers_sheet_id)

@st.cache_data
def load_census():
    return load_sheet(census_sheet_id)

#providers = load_providers()

#print("Sheet names:", list(providers.keys()))

#for sheet_name, df in providers.items():
#    print(f"\n=== {sheet_name} ===")
#    print(df.head())
