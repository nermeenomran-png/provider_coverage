
import streamlit as st
import pandas as pd
from utils.data_loader import load_providers, load_census
from utils.map_builder import MapBuilder 

st.title("FMH Provider Coverage")

providers = load_providers()

providers_data = providers["ALL"]

password = st.sidebar.text_input(
    "Census Password",
    type="password"
)

heatmap_df = pd.DataFrame()
selected_sources = []

if password == st.secrets["app_password"]:

    census = load_census()

    selected = st.multiselect(
        "Heatmap Layers",
        sorted(census.keys())
    )

    if selected:
        heatmap_df = pd.concat(
            [census[s] for s in selected],
            ignore_index=True
        )

        source_column = next((col for col in ["Source", "source"] if col in heatmap_df.columns), None)
        if source_column:
            source_options = sorted({str(value) for value in heatmap_df[source_column].dropna().astype(str).tolist()})
            selected_sources = st.multiselect(
                "Filter by Source",
                source_options,
                default=source_options
            )

            if selected_sources:
                heatmap_df = heatmap_df[heatmap_df[source_column].astype(str).isin(selected_sources)]


# Initialize the map builder and render the figure
map_builder = MapBuilder(heatmap_df, providers_data)
fig = map_builder.build_map(source=selected_sources or None)

if fig and len(fig.data) > 0:
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Select a census layer and enter the correct password to view the map.")

