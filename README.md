# Lily Bouquet

Ramo de lilis giratorio con mariposa azul, renderizado en arte ASCII con Python (numpy + pygame).

## Instalación

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

Ventana interactiva:

```bash
python src/lily_bouquet.py
```

Teclas: `ESPACIO` pausa, `R` reinicia, `S` graba video sin pérdida, `Shift+S` graba video para redes, `ESC` cancela/sale.

Exportar sin abrir ventana:

```bash
python src/lily_bouquet.py --export social            # MP4 H.264 (video/lily_bouquet.mp4)
python src/lily_bouquet.py --export lossless          # video/lily_bouquet_lossless.mp4
python src/lily_bouquet.py --export social --scale 2  # 4K
```

El video se guarda en la carpeta `video/`.

## Ver el resultado en GitHub

Ve a **Actions → Render preview → Run workflow**. Al terminar, descarga el MP4 desde *Artifacts*.
