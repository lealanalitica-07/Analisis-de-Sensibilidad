"""Publica index.html como app de Streamlit, a pantalla completa."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Análisis de alternativas INALDE", page_icon="📊", layout="wide")
st.markdown(
    """<style>
    header[data-testid="stHeader"], footer {display: none;}
    .stApp, .stMain {background: #fff;}
    .stMain {overflow: hidden !important;}
    .stMainBlockContainer {padding: 0 !important; max-width: 100% !important;}
    .stMainBlockContainer > div {gap: 0 !important;}
    iframe {height: 100vh !important; display: block;}
    </style>""",
    unsafe_allow_html=True,
)
st.iframe(Path(__file__).with_name("index.html"), height=900)
