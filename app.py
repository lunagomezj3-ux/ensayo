"""Ramo de lirios: video sin controles (no se puede pausar), imagen a la izquierda y frase a la derecha."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ---- Lo que puedes cambiar ----------------------------------------------
COLOR = "violeta"                      # rosa | violeta | naranja | amarillo   (o ?color=naranja en la URL)
FRASE = "Eres la flor más bonita de mi jardín 🌸"
IMAGEN = "izquierda.jpg"               # archivo dentro de la carpeta static/
# --------------------------------------------------------------------------

HERE = Path(__file__).resolve().parent
COLORES = ("rosa", "violeta", "naranja", "amarillo")

st.set_page_config(page_title="Ramo de lirios", page_icon="🌸", layout="wide",
                   initial_sidebar_state="collapsed")

color = st.query_params.get("color", COLOR)
if color not in COLORES:
    color = COLOR

st.markdown(
    """
    <style>
      #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none !important;}
      .stApp {background: #050505;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {height: 100vh !important; border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

video = HERE / "static" / f"lily_bouquet_{color}.mp4"
if not video.exists():
    st.error(f"Falta static/{video.name}. Súbelo al repositorio de GitHub dentro de la carpeta static.")
else:
    html = (HERE / "template.html").read_text(encoding="utf-8")
    html = (html.replace("__IMG__", f"/app/static/{IMAGEN}")
                .replace("__VIDEO__", f"/app/static/{video.name}")
                .replace("__PHRASE__", FRASE))
    components.html(html, height=900, scrolling=False)
