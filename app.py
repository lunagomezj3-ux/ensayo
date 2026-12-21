"""Ramo de lirios: video sin controles, foto + carta a la izquierda y frase a la derecha.
Todos los archivos van juntos en la raíz del repositorio (sin carpetas)."""
import base64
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
      .block-container {padding: 2vh 3vw !important; max-width: 100% !important;}
      [data-testid="stHorizontalBlock"] {align-items: center;}
      video {pointer-events: none !important; max-height: 94vh; object-fit: contain; width: 100%; position: relative; z-index: 1; mix-blend-mode: screen;}
      video::-webkit-media-controls {display: none !important;}
      video::-webkit-media-controls-enclosure {display: none !important;}
      video::-webkit-media-controls-panel {display: none !important;}
      @media (max-width: 800px) {.carta {max-height: none !important;}}

  .stApp {background: radial-gradient(ellipse at 20% 10%, #2a1245 0%, rgba(42,18,69,0) 45%), radial-gradient(ellipse at 85% 90%, #3d0f33 0%, rgba(61,15,51,0) 45%), #050505;}
  .petalos {position: fixed; inset: 0; pointer-events: none; overflow: hidden; z-index: 0;}
  .petalos span {position: absolute; top: -10%; opacity: .0; animation: caer linear infinite;}
  @keyframes caer {0% {transform: translateY(0) rotate(0deg); opacity: 0;} 10% {opacity: .55;} 90% {opacity: .45;} 100% {transform: translateY(115vh) rotate(360deg); opacity: 0;}}
  .tarjeta {position: relative; z-index: 1; background: rgba(255,255,255,.045); border: 1px solid rgba(205,160,255,.28);
            border-radius: 26px; padding: 26px 24px; box-shadow: 0 10px 50px rgba(120,50,200,.18), inset 0 0 30px rgba(255,255,255,.02);
            backdrop-filter: blur(6px); color: #f3e9f5; font-family: Georgia, "Times New Roman", serif;}
  .foto {display: block; width: 170px; height: 170px; margin: 0 auto 14px; border-radius: 50%; background-color: #fff; background-repeat: no-repeat; background-size: auto 150%; background-position: 5% 14%;
         border: 3px solid #d9b8ff; box-shadow: 0 0 0 6px rgba(217,184,255,.15), 0 0 40px rgba(190,110,255,.45);}
  .titulo {text-align: center; font-size: 26px; letter-spacing: .5px; color: #ffd6ea; margin: 0;}
  .adorno {text-align: center; color: #d9b8ff; letter-spacing: 8px; font-size: 14px; margin: 6px 0 14px; opacity: .9;}
  .carta {font-size: 15px; line-height: 1.65; max-height: 44vh; overflow-y: auto; padding-right: 10px; text-align: left; color: #efe3f3;}
  .carta p {margin: 0 0 12px;}
  .carta::-webkit-scrollbar {width: 6px;} .carta::-webkit-scrollbar-thumb {background: rgba(217,184,255,.4); border-radius: 6px;}
  .comilla {font-size: 80px; line-height: .6; color: #d9b8ff; opacity: .55; text-align: center; height: 40px;}
  .frase {font-style: italic; font-size: clamp(19px, 1.9vw, 28px); line-height: 1.55; text-align: center; padding: 6px 4px;}
  .firma {text-align: center; color: #ffb6d5; font-size: 22px; letter-spacing: 10px; margin-top: 14px;}
    </style>
    <div class="petalos"><span style="left:6%;font-size:18px;animation-duration:14s;animation-delay:0s">🌸</span><span style="left:18%;font-size:14px;animation-duration:18s;animation-delay:4s">✿</span><span style="left:30%;font-size:20px;animation-duration:16s;animation-delay:8s">🌸</span><span style="left:44%;font-size:13px;animation-duration:20s;animation-delay:2s">✿</span><span style="left:57%;font-size:19px;animation-duration:15s;animation-delay:6s">🌸</span><span style="left:70%;font-size:15px;animation-duration:19s;animation-delay:10s">✿</span><span style="left:82%;font-size:21px;animation-duration:17s;animation-delay:3s">🌸</span><span style="left:93%;font-size:14px;animation-duration:21s;animation-delay:7s">✿</span></div>
    """,
    unsafe_allow_html=True,
)

video = HERE / f"lily_bouquet_{color}.mp4"
imagen = HERE / IMAGEN

if not video.exists():
    st.error(f"Falta el archivo {video.name}. Súbelo al repositorio de GitHub junto a app.py.")
else:
    foto = ""
    if imagen.exists():
        b64 = base64.b64encode(imagen.read_bytes()).decode()
        foto = f'<div class="foto" style="background-image:url(data:image/jpeg;base64,{b64})"></div>'
    parrafos = "".join(f"<p>{html.escape(p)}</p>" for p in CARTA.split("\n") if p.strip())
    izq_html = (f'<div class="tarjeta">{foto}<div class="titulo">{html.escape(TITULO)}</div>'
                f'<div class="adorno">✿ ❀ ✿</div><div class="carta">{parrafos}</div></div>')
    der_html = (f'<div class="tarjeta"><div class="comilla">“</div><div class="frase">{html.escape(FRASE)}</div>'
                f'<div class="firma">🌸</div></div>')

    izq, centro, der = st.columns([1.15, 1, 1], gap="large", vertical_alignment="center")
    with izq:
        st.markdown(izq_html, unsafe_allow_html=True)
    with centro:
        st.video(str(video), loop=True, autoplay=True, muted=True)
    with der:
        st.markdown(der_html, unsafe_allow_html=True)
