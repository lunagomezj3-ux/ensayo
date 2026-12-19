"""Ramo de lirios y mariposa azul: app Streamlit para verlo en el navegador.

La animación (lily_bouquet.py) se dibuja con letras usando pygame. Aquí se
renderiza en modo oculto (sin ventana) y se muestra como video o fotograma.
"""
import os

# Pygame sin ventana ni sonido (necesario en un servidor). Antes de importar pygame.
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

import tempfile
import threading
import time
from pathlib import Path

import numpy as np
import pygame
import streamlit as st

import lily_bouquet as L

ROOT = Path(__file__).resolve().parent
READY_VIDEO = ROOT / "video" / "lily_bouquet.mp4"
TOTAL_SECONDS = L.INTRO_SECONDS + L.LOOP_SECONDS  # 15 s
QUALITY = {
    "Rápida (432 × 768)": 0.4,
    "Normal (648 × 1152)": 0.6,
    "Alta (864 × 1536)": 0.8,
    "Máxima (1080 × 1920)": 1.0,
}

st.set_page_config(page_title="Ramo de lirios", page_icon="🌸", layout="centered")


@st.cache_resource
def start_pygame() -> threading.Lock:
    pygame.display.init()
    pygame.font.init()
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    return threading.Lock()  # un solo render a la vez (el motor comparte estado)


@st.cache_resource(max_entries=2)
def get_painter(width: int, height: int) -> "L.Painter":
    return L.Painter(width, height)


def canvas_size(scale: float) -> tuple[int, int]:
    return tuple(2 * round(v * scale / 2) for v in (L.WIDTH, L.HEIGHT))


def to_array(canvas: pygame.Surface) -> np.ndarray:
    return pygame.surfarray.array3d(canvas).swapaxes(0, 1).copy()


def render_frame(scale: float, seconds: float, username: str) -> np.ndarray:
    lock = start_pygame()
    with lock:
        L.USERNAME = username.strip() or " "
        painter = get_painter(*canvas_size(scale))
        return to_array(painter.draw(seconds))


def render_video(scale: float, username: str, bar) -> bytes:
    import imageio.v2 as imageio

    lock = start_pygame()
    frames = round(TOTAL_SECONDS * L.FPS)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "lily.mp4"
        writer = imageio.get_writer(
            str(path), fps=L.FPS, codec="libx264", quality=None, pixelformat="yuv420p",
            macro_block_size=2,
            ffmpeg_params=["-crf", "18", "-preset", "veryfast", "-movflags", "+faststart"],
        )
        try:
            with lock:
                L.USERNAME = username.strip() or " "
                painter = get_painter(*canvas_size(scale))
                for i in range(frames):
                    writer.append_data(to_array(painter.draw(i / L.FPS)))
                    if i % 10 == 0 or i == frames - 1:
                        bar.progress((i + 1) / frames, text=f"Dibujando fotograma {i + 1} de {frames}")
        finally:
            writer.close()
        return path.read_bytes()


# ------------------------------------------------------------------ interfaz
st.title("🌸 Ramo de lirios")
st.caption("Un ramo de lirios y rosas, con una mariposa azul morpho, dibujado con letras.")

with st.sidebar:
    st.header("Ajustes")
    quality_name = st.select_slider("Calidad", list(QUALITY), value="Normal (648 × 1152)")
    scale = QUALITY[quality_name]
    username = st.text_input("Texto de la esquina", value=L.USERNAME,
                             help="El nombre que sale abajo a la izquierda. Déjalo vacío para quitarlo.")
    st.caption("La calidad afecta al video que generes y al fotograma. "
               "El video listo siempre se ve igual.")

tab_video, tab_frame, tab_info = st.tabs(["🎬 Video", "🔎 Fotograma a fotograma", "ℹ️ Cómo funciona"])

with tab_video:
    if READY_VIDEO.exists():
        st.subheader("Video listo")
        st.video(str(READY_VIDEO))
        st.download_button("⬇️ Descargar este video", READY_VIDEO.read_bytes(),
                           file_name="lily_bouquet.mp4", mime="video/mp4")
        st.divider()

    st.subheader("Generar uno nuevo")
    st.write(f"Dibuja los {TOTAL_SECONDS:.0f} segundos completos ({L.INTRO_SECONDS:.0f} s de entrada "
             f"y {L.LOOP_SECONDS:.0f} s que se repiten) con la calidad y el texto que elegiste.")
    key = (scale, username.strip())
    store = st.session_state.setdefault("videos", {})
    if st.button("✨ Generar video", type="primary"):
        bar = st.progress(0.0, text="Preparando la escena…")
        started = time.time()
        store.clear()  # guarda solo el último para no gastar memoria
        store[key] = render_video(scale, username, bar)
        bar.empty()
        st.success(f"Listo en {time.time() - started:.0f} s.")
    if key in store:
        st.video(store[key])
        st.download_button("⬇️ Descargar video generado", store[key],
                           file_name=f"lily_bouquet_{int(scale * 100)}.mp4", mime="video/mp4")

with tab_frame:
    st.write("Mueve el control para ver cualquier instante. "
             f"De 0 a {L.INTRO_SECONDS:.0f} s las flores se arman y se abren; después gira en bucle.")
    seconds = st.slider("Segundo", 0.0, float(TOTAL_SECONDS), 6.0, 1 / L.FPS, format="%.2f s")
    frame = render_frame(scale, seconds, username)
    st.image(frame, width="stretch")
    import io
    from PIL import Image  # viene con Streamlit

    buf = io.BytesIO()
    Image.fromarray(frame).save(buf, format="PNG")
    st.download_button("⬇️ Descargar esta imagen", buf.getvalue(),
                       file_name=f"lily_{seconds:.2f}s.png", mime="image/png")

with tab_info:
    st.markdown(
        """
**¿Qué estás viendo?**
Cada punto del ramo (pétalos, rosas, hojas, papel y lazo) es una nube de puntos 3D.
Se proyecta a la pantalla y, en lugar de pintar píxeles, cada celda se rellena con una letra
(`lily()`, `rose()`, `leaf;`, `fly()`…) del color y brillo que le toca. Por eso todo está hecho de texto.

**Línea de tiempo**
- **0 – 4 s:** los puntos de polvo azul que suelta la mariposa se posan y forman el ramo; los lirios se abren.
- **4 – 15 s:** el ramo gira, respira y la cámara se acerca a un lirio (con gotas de rocío).

**Archivos**
- `lily_bouquet.py`: la animación original, sin cambios.
- `app.py`: esta página.
- `video/lily_bouquet.mp4`: el video ya renderizado, para que cargue al instante.

Para ver la animación en una ventana en tu computador: `python lily_bouquet.py`
(barra espaciadora = pausa, `R` = reiniciar, `S` = grabar video).
"""
    )
