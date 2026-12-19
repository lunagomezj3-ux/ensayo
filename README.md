# 🌸 Ramo de lirios (app Streamlit)

Ramo de lirios y rosas con una mariposa azul morpho, dibujado con letras.
La animación original está en `lily_bouquet.py`; `app.py` la muestra en el navegador.

## Probar en tu computador
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicarla (igual que SIRENA)
1. Sube **el contenido de esta carpeta** (que `app.py` y `requirements.txt` queden en la raíz del repositorio) a un repositorio de GitHub (incluida `video/lily_bouquet.mp4`).
2. En https://share.streamlit.io elige **New app**, selecciona el repositorio y como archivo principal `app.py`.
3. `requirements.txt` instala las librerías y `packages.txt` instala la fuente de monoespaciado en el servidor.

## Archivos
| Archivo | Para qué sirve |
|---|---|
| `app.py` | La página (video, fotograma a fotograma, explicación) |
| `lily_bouquet.py` | Animación original, sin modificar |
| `video/lily_bouquet.mp4` | Video ya renderizado para que cargue al instante |
| `.streamlit/config.toml` | Colores de la página |
| `requirements.txt`, `packages.txt` | Dependencias |

## Notas
- Generar un video nuevo tarda de 15 a 60 s según la calidad.
- El texto de la esquina (por defecto el del script original) se cambia desde la barra lateral.

- Si sale «Error installing requirements»: en la app pulsa **Manage app** y mira el registro; en **Advanced settings** al desplegar puedes elegir Python 3.12.
- Se usa `pygame-ce` (es el mismo pygame, con versiones para los Python más nuevos).
