"""Ramo de lirios: video sin controles, foto + carta a la izquierda y frase a la derecha.
Todos los archivos van juntos en la raíz del repositorio (sin carpetas)."""
import html
from pathlib import Path

import streamlit as st

# ---- Lo que puedes cambiar ----------------------------------------------
COLOR = "violeta"                      # rosa | violeta | naranja | amarillo   (o ?color=naranja en la URL)
IMAGEN = "izquierda.jpg"
TITULO = "Para Jelen Nalaly"
FRASE = 'Eres ese faro que, sin importar la oscuridad del camino, siempre encuentra la manera de iluminar la vida de quienes tienen la dicha de compartir contigo. Tu luz se refleja en esa sonrisa tan tuya y en tus carcajadas, que tienen el don de transformar cualquier día gris en uno lleno de alegría.'
CARTA = 'Parece mentira lo rápido que vuela el tiempo, ¿verdad? Jajaja. Este año estuvo bastante movido, lleno de situaciones inesperadas, momentos curiosos y experiencias que seguramente quedarán guardadas en la memoria. Pero, entre tantas vueltas que dio la vida, tuve la oportunidad de conocerlos a ustedes y, sobre todo, de coincidir contigo.\nFue algo bastante repentino, de esas casualidades que uno no planea, pero que terminan convirtiéndose en bonitos recuerdos. Y es que hay personas que tienen una manera muy particular de hacerse notar, no por grandes cosas, sino por esos pequeños detalles que terminan alegrando los días. En tu caso, esa sonrisa y esas carcajadas que parecen tener luz propia, capaces de cambiar el ambiente y hacer más agradables hasta los momentos más sencillos.\nQuiero agradecerte por todo lo que pudimos compartir durante este año, por las conversaciones, las risas y cada uno de esos momentos que, aunque quizá parecieran cotidianos, tienen su propio valor. También quiero reconocer todo el esfuerzo que pusiste en tus compromisos y en cada una de las metas que te propusiste. Porque tuve la oportunidad de ver un poquito de esa mujer capaz, inteligente, independiente, linda y perseverante que eres, y de admirar la determinación con la que buscas aquello que quieres conseguir.\nPor eso, en esta Navidad quiero desearte muchísima felicidad, tranquilidad y momentos bonitos junto a las personas que aprecias. Que el próximo año llegue cargado de oportunidades, aprendizajes y, sobre todo, de motivos para seguir sonriendo. Que nunca te falte la confianza en ti misma, porque si hay algo que espero que tengas siempre presente es que eres capaz de conseguir todo aquello por lo que trabajas.\nNo dudes de tus capacidades ni de tus sueños. Sigue construyendo ese camino que tienes en mente, persiguiendo tus propósitos y demostrando esa perseverancia que te caracteriza. Quizá algunas cosas tomen más tiempo del esperado, pero estoy seguro de que, con tu inteligencia, independencia y determinación, irás alcanzando cada una de ellas.\nY si algo quisiera dejarte como último recordatorio, es que nunca pierdas esa sonrisa ni esas carcajadas que hacen más luminosos los días de quienes tienen la fortuna de compartir contigo.\nTe deseo lo mejor hoy, mañana y en cada etapa que venga. Se te quiere mucho, Jelen Nalaly. ¡Feliz Navidad y un maravilloso Año Nuevo!'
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
      video {pointer-events: none !important; max-height: 94vh; object-fit: contain; width: 100%;}
      video::-webkit-media-controls {display: none !important;}
      video::-webkit-media-controls-enclosure {display: none !important;}
      video::-webkit-media-controls-panel {display: none !important;}
      [data-testid="stImage"] img {border-radius: 18px; max-height: 32vh; width: auto !important; margin: 0 auto; display: block;
                                   object-fit: cover; box-shadow: 0 0 40px rgba(180, 90, 255, .25);}
      .titulo {font-family: Georgia, serif; font-size: 22px; color: #f3e9f5; text-align: center; margin: 14px 0 8px;}
      .carta {font-family: Georgia, "Times New Roman", serif; color: #f3e9f5; font-size: 15px; line-height: 1.55;
              max-height: 50vh; overflow-y: auto; padding: 4px 12px 4px 4px; text-align: left;}
      .carta p {margin: 0 0 12px;}
      .frase {font-family: Georgia, "Times New Roman", serif; font-style: italic; color: #f3e9f5;
              font-size: clamp(20px, 2.1vw, 32px); line-height: 1.45; text-align: center;}
      @media (max-width: 800px) {.carta {max-height: none;} [data-testid="stImage"] img {max-height: 45vh;}}
    </style>
    """,
    unsafe_allow_html=True,
)

video = HERE / f"lily_bouquet_{color}.mp4"
imagen = HERE / IMAGEN

if not video.exists():
    st.error(f"Falta el archivo {video.name}. Súbelo al repositorio de GitHub junto a app.py.")
else:
    izq, centro, der = st.columns([1.15, 1, 1], gap="large", vertical_alignment="center")
    with izq:
        if imagen.exists():
            st.image(str(imagen))
        parrafos = "".join(f"<p>{html.escape(p)}</p>" for p in CARTA.split("\n") if p.strip())
        st.markdown(f'<div class="titulo">{html.escape(TITULO)}</div><div class="carta">{parrafos}</div>',
                    unsafe_allow_html=True)
    with centro:
        st.video(str(video), loop=True, autoplay=True, muted=True)
    with der:
        st.markdown(f'<div class="frase">{html.escape(FRASE)}</div>', unsafe_allow_html=True)
