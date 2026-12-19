# 🌸 Ramo de lirios

Animación del ramo de lirios con la mariposa azul: sin controles, no se puede pausar, con una imagen a la izquierda y una frase a la derecha.

## Estructura
```
app.py                 página (Streamlit), archivo principal
template.html          diseño de la página
requirements.txt       solo streamlit
.streamlit/config.toml tema + servir archivos de static/
static/
  lily_bouquet_rosa.mp4 | _violeta | _naranja | _amarillo
  izquierda.jpg        la imagen de la izquierda (cámbiala por la tuya)
lily_bouquet.html      lo mismo sin Streamlit (doble clic)
```
`config.toml` debe quedar en una carpeta llamada `.streamlit`.

## Personalizar
- Color: en `app.py` cambia `COLOR`, o abre la página con `?color=naranja`.
- Frase: cambia `FRASE` en `app.py` (y en `lily_bouquet.html`, la línea con la clase `phrase`).
- Imagen: reemplaza `static/izquierda.jpg` por la tuya con el mismo nombre.
