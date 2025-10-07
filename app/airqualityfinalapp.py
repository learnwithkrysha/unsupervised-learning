# india_city_aqi_auto_cluster.py
import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import plotly.express as px

# --------------------
# Page Setup
# --------------------
st.set_page_config(page_title="India City AQI Clustering", layout="wide")
st.title("🏙️ India City AQI Clustering Dashboard")
st.markdown("Upload a CSV with cities and AQI values — this app will automatically cluster them and assign AQI categories.")

# --------------------
# CSV Upload
# --------------------
uploaded_file = st.sidebar.file_uploader("📤 Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df_raw = pd.read_csv(uploaded_file)

    # Validate columns
    required_columns = {"City", "AQI", "Latitude", "Longitude"}
    if not required_columns.issubset(df_raw.columns):
        st.error(f"❌ CSV must contain columns: {', '.join(required_columns)}")
    else:
        # --------------------
        # Sidebar Controls
        # --------------------
        st.sidebar.header("⚙️ Controls")
        num_clusters = st.sidebar.slider("Number of Clusters", 2, 3, 4)

        # --------------------
        # Clustering
        # --------------------
        scaler = StandardScaler()
        df_scaled = scaler.fit_transform(df_raw[["AQI"]])

        kmeans = KMeans(n_clusters=num_clusters, random_state=42)
        df_raw["Cluster"] = kmeans.fit_predict(df_scaled)

        # --------------------
        # Map Clusters to AQI Categories based on mean AQI
        # --------------------
        cluster_order = df_raw.groupby("Cluster")["AQI"].mean().sort_values().index
        category_labels = ["Excellent", "Good", "Moderate", "Poor"][:num_clusters]
        cluster_to_category = {cluster: category_labels[i] for i, cluster in enumerate(cluster_order)}
        df_raw["AQI_Category"] = df_raw["Cluster"].map(cluster_to_category)

        # --------------------
        # Color Mapping
        # --------------------
        color_map = {
            "Poor": "#d73027",
            "Moderate": "#fee08b",
            "Good": "#1a9850",
            "Excellent": "#66bd63"
        }

        # --------------------
        # Stats Overview
        # --------------------
        st.subheader("📌 AQI Category Summary")
        col_list = st.columns(num_clusters)
        for i, category in enumerate(df_raw["AQI_Category"].unique()):
            count = df_raw[df_raw["AQI_Category"] == category].shape[0]
            col_list[i].metric(label=category, value=f"{count} Cities")

        # --------------------
        # Bar Chart
        # --------------------
        st.subheader("🌫️ AQI Levels by City")
        fig_bar = px.bar(
            df_raw,
            x="City",
            y="AQI",
            color="AQI_Category",
            color_discrete_map=color_map,
            text="AQI",
            title="AQI by City"
        )
        fig_bar.update_traces(textposition="outside")
        st.plotly_chart(fig_bar, use_container_width=True)

        # --------------------
        # Scatter Plot
        # --------------------
        st.subheader("📍 Clustering Results")
        fig_scatter = px.scatter(
            df_raw,
            x="AQI",
            y="Cluster",
            size="AQI",
            color="AQI_Category",
            text="City",
            color_discrete_map=color_map,
            title="City Clusters Based on AQI"
        )
        fig_scatter.update_traces(textposition='top center')
        st.plotly_chart(fig_scatter, use_container_width=True)

        # --------------------
        # Map Visualization
        # --------------------
        st.subheader("🗺️ Geographic Distribution")
        fig_map = px.scatter_mapbox(
            df_raw,
            lat="Latitude",
            lon="Longitude",
            size="AQI",
            color="AQI_Category",
            color_discrete_map=color_map,
            hover_name="City",
            zoom=4,
            mapbox_style="carto-positron"
        )
        st.plotly_chart(fig_map, use_container_width=True)

        # --------------------
        # Data Table
        # --------------------
        st.subheader("📄 Detailed Data")
        st.dataframe(df_raw)

else:
    st.info("📄 Please upload a CSV file with columns: City, AQI, Latitude, Longitude.")
