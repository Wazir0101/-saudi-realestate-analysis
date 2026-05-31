# ============================================================
# PROJECT  : Saudi Arabia Real Estate Analysis
# FILE     : app.py
# PURPOSE  : Build an interactive web dashboard using Streamlit
#            This combines ALL charts from Day 3 into one app
#            Users can filter data using the sidebar
# ============================================================


# ============================================================
# STEP 1 — IMPORT LIBRARIES
# streamlit → turns Python code into a web dashboard
# pandas    → load and filter data
# plotly    → interactive charts (same as Day 3)
# ============================================================
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# ============================================================
# STEP 2 — PAGE CONFIGURATION
# This must always be the FIRST streamlit command
# Sets the browser tab title, icon, and layout
# layout='wide' → uses full screen width (better for dashboards)
# ============================================================
st.set_page_config(
    page_title="Saudi Real Estate Dashboard",
    page_icon="🏠",
    layout="wide"
)


# ============================================================
# STEP 3 — LOAD THE CLEANED DATASET
# @st.cache_data → caches the data so it doesn't reload
# every time the user changes a filter (makes app faster)
# ============================================================
@st.cache_data
def load_data():
    df = pd.read_csv('SA_Aqar_cleaned.csv', encoding='utf-8-sig')
    return df

df = load_data()


# ============================================================
# STEP 4 — DASHBOARD TITLE & DESCRIPTION
# st.title()    → big heading at the top
# st.markdown() → smaller text below the title
# ============================================================
st.title("🏠 Saudi Arabia Real Estate Dashboard")
st.markdown("**Rental market analysis across Riyadh, Dammam, Al Khobar and more — powered by Aqar dataset**")
st.markdown("---")


# ============================================================
# STEP 5 — SIDEBAR FILTERS
# The sidebar appears on the left side of the dashboard
# Users can filter the data without touching any code
# All charts below will automatically update when filters change
# ============================================================
st.sidebar.header("🔍 Filter Data")

# FILTER 1 — City
# st.sidebar.multiselect → dropdown where user picks one or more cities
all_cities = sorted(df['city'].dropna().unique().tolist())
selected_cities = st.sidebar.multiselect(
    "Select City",
    options=all_cities,
    default=all_cities       # by default all cities are selected
)

# FILTER 2 — Number of Bedrooms
all_beds = sorted(df['bedrooms'].unique().tolist())
selected_beds = st.sidebar.multiselect(
    "Select Bedrooms",
    options=all_beds,
    default=all_beds
)

# FILTER 3 — Price Range Slider
min_price = int(df['price'].min())
max_price = int(df['price'].max())
price_range = st.sidebar.slider(
    "Price Range (SAR/Year)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)   # default = full range
)


# ============================================================
# STEP 6 — APPLY FILTERS TO DATAFRAME
# We filter the original df based on what user selected
# This filtered_df is used in ALL charts below
# ============================================================
filtered_df = df[
    (df['city'].isin(selected_cities)) &
    (df['bedrooms'].isin(selected_beds)) &
    (df['price'] >= price_range[0]) &
    (df['price'] <= price_range[1])
]


# ============================================================
# STEP 7 — KPI METRICS (Key Performance Indicators)
# These are the 4 summary numbers shown at the top
# st.metric() → displays a number with a label
# col1, col2... → divides the screen into columns side by side
# ============================================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🏘️ Total Listings",
        value=f"{len(filtered_df):,}"
    )

with col2:
    st.metric(
        label="💰 Average Price (SAR)",
        value=f"{filtered_df['price'].mean():,.0f}"
    )

with col3:
    st.metric(
        label="📐 Average Size (sqm)",
        value=f"{filtered_df['size'].mean():,.0f}"
    )

with col4:
    st.metric(
        label="🛏️ Most Common Bedrooms",
        value=f"{int(filtered_df['bedrooms'].mode()[0])} beds"
    )

st.markdown("---")


# ============================================================
# STEP 8 — CHART ROW 1
# We place Chart 1 and Chart 2 side by side using columns
# ============================================================
col_left, col_right = st.columns(2)

# --- Chart 1: Average Price by City ---
with col_left:
    st.subheader("💰 Average Rental Price by City")

    avg_city = (
        filtered_df.groupby('city')['price']
        .mean()
        .reset_index()
        .sort_values('price', ascending=False)
    )

    fig1 = px.bar(
        avg_city,
        x='city', y='price',
        color='price',
        color_continuous_scale='Reds',
        labels={'city': 'City', 'price': 'Avg Price (SAR)'},
        text_auto='.0f'
    )
    fig1.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig1, use_container_width=True)

# --- Chart 2: Price by Bedrooms ---
with col_right:
    st.subheader("🛏️ Average Price by Bedrooms")

    avg_beds = (
        filtered_df.groupby('bedrooms')['price']
        .mean()
        .reset_index()
        .sort_values('bedrooms')
    )

    fig2 = px.bar(
        avg_beds,
        x='bedrooms', y='price',
        color='price',
        color_continuous_scale='Blues',
        labels={'bedrooms': 'Bedrooms', 'price': 'Avg Price (SAR)'},
        text_auto='.0f'
    )
    fig2.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig2, use_container_width=True)


st.markdown("---")


# ============================================================
# STEP 9 — CHART ROW 2
# ============================================================
col_left2, col_right2 = st.columns(2)

# --- Chart 3: Size vs Price Scatter ---
with col_left2:
    st.subheader("🏠 Property Size vs Price")

    fig3 = px.scatter(
        filtered_df,
        x='size', y='price', color='city',
        labels={'size': 'Size (sqm)', 'price': 'Price (SAR)'},
        opacity=0.6,
        hover_data=['bedrooms', 'bathrooms']
    )
    fig3.update_layout(height=400)
    st.plotly_chart(fig3, use_container_width=True)

# --- Chart 4: Price Box Plot by City ---
with col_right2:
    st.subheader("📦 Price Distribution by City")

    fig4 = px.box(
        filtered_df,
        x='city', y='price', color='city',
        labels={'city': 'City', 'price': 'Price (SAR)'},
        points='outliers'
    )
    fig4.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig4, use_container_width=True)


st.markdown("---")


# ============================================================
# STEP 10 — FULL WIDTH CHART: Correlation Heatmap
# This chart is wide so we give it the full screen
# ============================================================
st.subheader("🔥 Feature Correlation Heatmap")
st.markdown("*Shows how strongly each feature is related to price and other features*")

numeric_cols = filtered_df.select_dtypes(include='number')
corr_matrix = numeric_cols.corr()

fig5 = go.Figure(data=go.Heatmap(
    z=corr_matrix.values,
    x=corr_matrix.columns.tolist(),
    y=corr_matrix.columns.tolist(),
    colorscale='RdBu',
    zmid=0,
    text=corr_matrix.round(2).values,
    texttemplate='%{text}',
))
fig5.update_layout(height=600)
st.plotly_chart(fig5, use_container_width=True)


# ============================================================
# STEP 11 — RAW DATA TABLE (optional view)
# Lets user see the actual filtered data rows
# st.expander → hides the table unless user clicks to expand
# ============================================================
st.markdown("---")
with st.expander("📋 View Raw Filtered Data"):
    st.dataframe(filtered_df.reset_index(drop=True))
    st.caption(f"Showing {len(filtered_df):,} listings based on your filters")