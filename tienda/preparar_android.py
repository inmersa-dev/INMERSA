"""Deja listo el proyecto de Android de la copia para tiendas: configuración, ícono, pantalla vertical.
Uso: bash tienda/crear_app.sh   (este archivo lo llama crear_app.sh en dos pasos: config y android)"""
import json, re, sys
from pathlib import Path

T = Path(__file__).resolve().parent
NOMBRE = re.search(r"^NOMBRE = '([^']+)'", (T / 'crear_copia.py').read_text(encoding='utf-8'), re.M)[1]
APP_ID = 'com.inmersa.serpiente'   # no depende del nombre; ya no se puede cambiar después de subirla a las tiendas

if sys.argv[1] == 'config':
    c = {'appId': APP_ID, 'appName': NOMBRE, 'webDir': '../www', 'backgroundColor': '#14030a'}
    (T / 'app' / 'capacitor.config.json').write_text(json.dumps(c, indent=2, ensure_ascii=False), encoding='utf-8')
else:
    from PIL import Image, ImageDraw
    main = T / 'app' / 'android' / 'app' / 'src' / 'main'
    m = main / 'AndroidManifest.xml'
    s = m.read_text(encoding='utf-8')
    if 'screenOrientation' not in s:
        s, n = re.subn(r'(<activity\b)', r'\1\n            android:screenOrientation="portrait"', s, count=1)
        assert n == 1
        m.write_text(s, encoding='utf-8')
    ic = {k: Image.open(T / 'icono' / f'{k}.png').convert('RGBA') for k in ('icono', 'fondo', 'frente')}
    for d, px in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
        r = main / 'res' / f'mipmap-{d}'
        r.mkdir(parents=True, exist_ok=True)
        cuadro = ic['icono'].resize((px, px), Image.LANCZOS)
        cuadro.save(r / 'ic_launcher.png')
        masc = Image.new('L', (px * 4, px * 4))
        ImageDraw.Draw(masc).ellipse((0, 0, px * 4 - 1, px * 4 - 1), fill=255)
        redondo = Image.new('RGBA', (px, px))
        redondo.paste(cuadro, (0, 0), masc.resize((px, px), Image.LANCZOS))
        redondo.save(r / 'ic_launcher_round.png')
        g = px * 108 // 48
        ic['frente'].resize((g, g), Image.LANCZOS).save(r / 'ic_launcher_foreground.png')
        ic['fondo'].resize((g, g), Image.LANCZOS).save(r / 'ic_launcher_background.png')
    capas = ('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
             '    <background android:drawable="@mipmap/ic_launcher_background"/>\n    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n</adaptive-icon>\n')
    v26 = main / 'res' / 'mipmap-anydpi-v26'
    v26.mkdir(parents=True, exist_ok=True)
    for n in ('ic_launcher', 'ic_launcher_round'):
        (v26 / f'{n}.xml').write_text(capas, encoding='utf-8')
