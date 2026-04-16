import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- ELITE BRANDING COLORS ---
EMAAR_DARK = "#0A1B37"  # Deep Midnight Blue
EMAAR_GOLD = "#C5A059"  # Refined Metallic Gold
SLATE_50 = "#F8FAFC"
SLATE_200 = "#E2E8F0"

st.set_page_config(page_title="Al-Munaffidh Platinum Intelligence", layout="wide")

# --- CUSTOM PROFESSIONAL CSS ---
st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', sans-serif;
        background-color: {SLATE_50};
    }}

    /* Luxury Metric Card Fix */
    div[data-testid="stMetric"] {{
        background: white;
        border: 1px solid {SLATE_200};
        padding: 30px !important;
        border-radius: 24px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.04);
        transition: all 0.3s ease;
    }}
    div[data-testid="stMetric"]:hover {{
        transform: translateY(-5px);
        border-color: {EMAAR_GOLD};
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
    }}

    /* Sidebar Dark Theme */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {EMAAR_DARK} 0%, #1E293B 100%);
        border-right: none;
    }}
    [data-testid="stSidebar"] * {{
        color: white !important;
    }}

    /* Typography Spacing */
    h1, h2, h3 {{
        letter-spacing: -0.03em;
        font-weight: 700;
        color: {EMAAR_DARK};
    }}
    
    .stMarkdown p {{
        line-height: 1.8;
        color: #475569;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- DATA FETCHING ENGINE ---
def fetch_data(company):
    try:
        response = requests.get(f"http://12