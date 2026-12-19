"""Ramo de lirios: al abrir la página, la animación se reproduce sola en bucle."""
from pathlib import Path

import streamlit as st

VIDEO = Path(__file__).resolve().parent / "video" / "lily_bouquet.mp4"

st.set_page_config(page_title="Ramo de lirios", page_icon="🌸", layout="centered",
                   initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
      #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none !important;}
      .stApp {background: #050505;}
      .block-container {padding: 0 !important; max-width: calc(100vh * 9 / 16) !important; margin: 0 auto;}
      video {width: 100%; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.video(str(VIDEO), loop=True, autoplay=True, muted=True)
