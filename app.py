"""Ramo de lirios: video sin controles, imagen a la izquierda y frase a la derecha.
Todos los archivos van juntos en la raíz del repositorio (sin carpetas)."""
from pathlib import Path

import streamlit as st

# ---- Lo que puedes cambiar ----------------------------------------------
COLOR = "violeta"                      # rosa | violeta | naranja | amarillo   (o ?color=naranja en la URL)
FRASE = "Eres la flor más bonita de mi jardín 🌸"
IMAGEN = "izquierda.jpg"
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
      .block-container {padding: 2vh 3vw !important; max-width: 100% !important;}
      [data-testid="stHorizontalBlock"] {align-items: center;}
      /* video sin controles y sin poder pausarlo */
      video {pointer-events: none !important; max-height: 94vh; object-fit: contain; width: 100%;}
      video::-webkit-media-controls {display: none !important;}
      video::-webkit-media-controls-enclosure {display: none !important;}
      video::-webkit-media-controls-panel {display: none !important;}
      [data-testid="stImage"] img {border-radius: 18px; max-height: 90vh; object-fit: cover;
                                   box-shadow: 0 0 40px rgba(180, 90, 255, .25);}
      .frase {font-family: Georgia, "Times New Roman", serif; font-style: italic; color: #f3e9f5;
              font-size: clamp(22px, 2.6vw, 40px); line-height: 1.4; text-align: center;}
    </style>
    """,
    unsafe_allow_html=True,
)

video = HERE / f"lily_bouquet_{color}.mp4"
imagen = HERE / IMAGEN

if not video.exists():
    st.error(f"Falta el archivo {video.name}. Súbelo al repositorio de GitHub junto a app.py.")
else:
    izq, centro, der = st.columns([1, 1.1, 1], gap="large", vertical_alignment="center")
    with izq:
        if imagen.exists():
            st.image(str(imagen), use_container_width=True)
    with centro:
        st.video(str(video), loop=True, autoplay=True, muted=True)
    with der:
        st.markdown(f'<div class="frase">{FRASE}</div>', unsafe_allow_html=True)
