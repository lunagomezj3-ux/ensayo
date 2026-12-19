"""Ramo de lirios: al abrir la página, la animación se reproduce sola en bucle."""
from pathlib import Path

import streamlit as st

HERE = Path(__file__).resolve().parent
VIDEO = next((p for p in (HERE / "lily_bouquet.mp4", HERE / "video" / "lily_bouquet.mp4") if p.exists()), None)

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

if VIDEO is None:
    st.error("Falta el archivo lily_bouquet.mp4. Súbelo al repositorio de GitHub junto a app.py.")
else:
    st.video(str(VIDEO), loop=True, autoplay=True, muted=True)
