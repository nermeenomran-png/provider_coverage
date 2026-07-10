import pandas as pd
import plotly.graph_objects as go
from plotly.colors import qualitative


class MapBuilder:
    def __init__(self, census_data, providers_data):
        self.census_data = census_data
        self.providers_data = providers_data

    def providers_points(self):
        if isinstance(self.providers_data, dict):
            providers_df = None
            for sheet in self.providers_data.values():
                if isinstance(sheet, pd.DataFrame):
                    providers_df = sheet
                    break
        else:
            providers_df = self.providers_data

        if providers_df is None or providers_df.empty:
            return []

        specialty_column = "Specialty" if "Specialty" in providers_df.columns else "specialty"
        points = []
        for _, row in providers_df.iterrows():
            points.append({
                "lat": row.get("latitude"),
                "lon": row.get("longitude"),
                "specialty": row.get(specialty_column, "Unknown")
            })
        return points

    def census_points(self):
        if isinstance(self.census_data, dict):
            census_df = None
            for sheet in self.census_data.values():
                if isinstance(sheet, pd.DataFrame):
                    census_df = sheet
                    break
        else:
            census_df = self.census_data

        if census_df is None or census_df.empty:
            return []

        points = []
        for _, row in census_df.iterrows():
            points.append({
                "lat": row.get("lat"),
                "lon": row.get("lng"),
                "Source": row.get("source")
            })
        return points

    def radius_layer(self, center_lat, center_lon, radius):
        return {
            "center": (center_lat, center_lon),
            "radius": radius,
        }

    def build_map(self, source=None):
        provider_points = self.providers_points()
        census_points = self.census_points(source=source)

        provider_df = pd.DataFrame(provider_points)
        census_df = pd.DataFrame(census_points)

        fig = go.Figure()

        if not provider_df.empty:
            specialties = provider_df["specialty"].fillna("Unknown").astype(str)
            unique_specialties = list(dict.fromkeys(specialties.tolist()))
            color_map = {
                specialty: color
                for specialty, color in zip(unique_specialties, qualitative.Set2)
            }
            provider_colors = specialties.map(color_map).tolist()

            fig.add_trace(
                go.Scattermapbox(
                    lat=provider_df["lat"],
                    lon=provider_df["lon"],
                    mode="markers",
                    marker=dict(size=10, color=provider_colors, opacity=0.9),
                    text=specialties,
                    hovertemplate="Specialty: %{text}<extra></extra>",
                    name="Providers",
                )
            )

        if not census_df.empty:
            fig.add_trace(
                go.Densitymapbox(
                    lat=census_df["lat"],
                    lon=census_df["lon"],
                    radius=20,
                    opacity=0.6,
                    name="Census Heatmap",
                )
            )

        if not provider_df.empty:
            center_lat = provider_df["lat"].mean()
            center_lon = provider_df["lon"].mean()
        elif not census_df.empty:
            center_lat = census_df["lat"].mean()
            center_lon = census_df["lon"].mean()
        else:
            center_lat = 0
            center_lon = 0

        fig.update_layout(
            mapbox=dict(
                style="open-street-map",
                center=dict(lat=center_lat, lon=center_lon),
                zoom=8,
            ),
            margin=dict(l=0, r=0, t=0, b=0),
            showlegend=True,
        )

        return fig
    

    