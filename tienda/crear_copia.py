"""Crea la copia de la Serpiente para las tiendas a partir de juegos/serpiente_persecucion.html.
Uso: python3 tienda/crear_copia.py [CARPETA_SALIDA]     (por defecto tienda/www, que no se guarda en git)

La versión de estudiantes no se toca: aquí solo se leen sus archivos. La copia
- usa las preguntas del cuerpo humano,
- lleva solo los audios que el juego usa (los viejos del plan gratis de Suno quedan fuera),
- no pide nada a internet,
- cuenta solo los órganos terminados,
- no tiene modo prueba ni avisos de anuncio de mentira.
Si el juego cambia y algún cambio de abajo ya no encaja, el programa se detiene y lo dice."""
import re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
JUEGOS = RAIZ / 'juegos'
SALIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / 'tienda' / 'www'
NOMBRE = 'Snake vs Germs'   # provisional: se cambia solo aquí
ANUNCIOS = False   # pendiente de decidir; mientras no haya anuncios reales, no se muestra ninguno

s = (JUEGOS / 'serpiente_persecucion.html').read_text(encoding='utf-8')


def cambia(patron, nuevo):
    global s
    s, n = re.subn(patron, lambda m: nuevo, s, flags=re.S | re.M)
    if n != 1:
        sys.exit(f'El juego cambió: este trozo aparece {n} veces y debía aparecer 1:\n  {patron}')


cambia(r'<title>[^<]*</title>', f'<title>{NOMBRE}</title>')
cambia(r'<h1>SERPIENTE<br>SANGUÍNEA</h1>', '<h1>' + NOMBRE.upper().replace(' VS ', ' VS<br>') + '</h1>')
cambia(r'<meta name="claude:search"[^>]*>\n', '')
cambia(r"^const BANCO_PREGUNTAS=[^\n]*$", "const BANCO_PREGUNTAS='cuerpo';")
cambia(r"^let bancoPrueba=null;[^\n]*\n", '')
cambia(r"^const TEST=[^\n]*$", 'const TEST=false;')
# audio: solo el que va dentro de la app
cambia(r"^// si el juego se abre fuera de su carpeta[^\n]*\nconst AUDIO_WEB=[^\n]*\n", '')
cambia(r"^music\.addEventListener\('error',[^\n]*\n", '')
cambia(r"let track='amb',trackWeb=false;", "let track='amb';")
cambia(r"\(trackWeb\?AUDIO_WEB:''\)\+", '')
cambia(r"\.catch\(\(\)=>fetch\(AUDIO_WEB\+u\)\.then\(r=>\{if\(!r\.ok\)throw 0;return r;\}\)\)", '')
# "Mi cuerpo" cuenta solo los órganos que ya se pueden jugar
cambia(r"^const savedCount=", "const HECHOS=ORGANS.filter(o=>o.lv.length).length;\nconst savedCount=")
if s.count('${ORGANS.length}') != 3:
    sys.exit('El juego cambió: revisar dónde se cuenta el total de órganos')
s = s.replace('${ORGANS.length}', '${HECHOS}')
if not ANUNCIOS:
    cambia(r"^function maybeAd\(next\)\{", 'function maybeAd(next){\n  return next(); // sin anuncios por ahora')
    cambia(r"^function outOfLives\(\)\{", 'function outOfLives(){\n  return endGame(false); // sin anuncios por ahora')

audios = sorted(set(re.findall(r"\['(SFX/[^']+\.mp3)'", s)) | {f'Musica/{n}.mp3' for n in re.findall(r"\['(serpiente_\w+)',", s)})
ajenos = [a for a in audios if 'serpiente' not in a]
if ajenos:
    sys.exit(f'Hay audios que no son los nuevos de la Serpiente: {ajenos}')
web = re.findall(r"https?://[^\s\"'`)<]+", s)
if web:
    sys.exit(f'La copia todavía apunta a internet: {web}')

if SALIDA.exists():
    if not (SALIDA / '.copia_tienda').exists():
        sys.exit(f'{SALIDA} ya existe y no la creó este programa; no la borro.')
    shutil.rmtree(SALIDA)
SALIDA.mkdir(parents=True)
(SALIDA / '.copia_tienda').touch()
(SALIDA / 'index.html').write_text(s, encoding='utf-8')
for a in audios:
    d = SALIDA / 'Audio' / a
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(JUEGOS / 'Audio' / a, d)
total = sum(f.stat().st_size for f in SALIDA.rglob('*') if f.is_file())
print(f'Copia lista en {SALIDA}: {len(audios)} audios, {total/1e6:.1f} MB')
