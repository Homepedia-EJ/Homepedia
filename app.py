import streamlit as st
import duckdb
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium

# ── Config page ──────────────────────────────────
st.set_page_config(
    page_title="Homepedia · Risque DPE",
    page_icon="🏠",
    layout="wide"
)

# ── Chargement données via DuckDB ─────────────────
PARQUET_URL = (
    "https://raw.githubusercontent.com/"
    "TON-USER/homepedia/main/data/dpe_gold.parquet"
)

@st.cache_data(ttl=3600)   # recharge max 1x/heure
def load_data() -> pd.DataFrame:
    return duckdb.query(f"""
        SELECT *
        FROM read_parquet('{PARQUET_URL}')
        ORDER BY score_risque_moy DESC
    """).df()

df = load_data()