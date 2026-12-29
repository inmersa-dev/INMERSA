// Crea el ícono de la app: node tienda/icono/crear_icono.js  (necesita playwright). Dibujo propio; el virus es el del juego.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const juego = fs.readFileSync(path.join(__dirname, '../../juegos/serpiente_persecucion.html'), 'utf8');
const virus = juego.match(/\bv1:"(data:image\/webp;base64,[^"]+)"/)[1];
const cuerpo = 'M205 905 C 420 985 700 930 690 790 C 680 660 330 740 250 610 C 205 530 250 455 330 425';
const fondo = `<defs><radialGradient id="f" cx=".55" cy=".42" r=".75"><stop offset="0" stop-color="#d42a45"/><stop offset=".55" stop-color="#7d1024"/><stop offset="1" stop-color="#2a0410"/></radialGradient></defs>
  <rect width="1024" height="1024" fill="url(#f)"/>`;
const dibujo = `<g transform="translate(-8 -42)"><defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ff5e2"/><stop offset="1" stop-color="#12a596"/></linearGradient></defs>
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="${cuerpo}" stroke="#12030a" stroke-width="206"/><path d="${cuerpo}" stroke="#14a899" stroke-width="160"/>
    <path d="${cuerpo}" stroke="#35dccb" stroke-width="104"/><path d="${cuerpo}" stroke="#0c7f74" stroke-width="104" stroke-dasharray="16 74" stroke-linecap="butt"/>
  </g>
  <path d="M380 500 L575 320 L600 575 Z" fill="#4a0714"/>
  <image href="${virus}" x="545" y="190" width="450" height="450"/>
  <g stroke="#12030a" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
    <path d="M330 470 Q470 480 640 610 Q560 690 420 665 Q270 640 225 540 Z" fill="#0f9488"/>
    <path d="M318 470 Q450 470 560 560 L470 500 Q400 430 330 430 Z" fill="#7d1024" stroke="none"/>
    <path d="M225 545 Q175 330 330 215 Q470 125 690 210 Q745 240 700 285 Q560 330 480 390 Q400 440 360 520 Q290 580 225 545 Z" fill="url(#v)"/>
    <path d="M560 338 L585 432 L640 304 Z" fill="#fff" stroke-width="16"/><path d="M455 408 L487 478 L522 366 Z" fill="#fff" stroke-width="16"/>
    <path d="M520 512 L548 440 L585 560 Z" fill="#fff" stroke-width="16"/>
    <path d="M360 285 Q440 225 520 268 Q490 350 405 345 Q365 330 360 285 Z" fill="#fff36b" stroke-width="18"/>
    <path d="M335 245 L530 262" fill="none" stroke-width="34"/>
  </g>
  <ellipse cx="452" cy="292" rx="17" ry="36" fill="#12030a"/><circle cx="640" cy="232" r="11" fill="#12030a"/>
  <path d="M300 300 Q325 240 385 212" fill="none" stroke="#d9fffa" stroke-width="20" stroke-linecap="round" opacity=".8"/></g>`;
const svg = (dentro) => `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">${dentro}</svg>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1024, height: 1024 } });
  const foto = async (nombre, dentro, omitBackground) => { await p.setContent(`<body style="margin:0;background:transparent">${svg(dentro)}</body>`); await p.waitForTimeout(150); await p.screenshot({ path: path.join(__dirname, nombre), omitBackground }); };
  await foto('icono.png', fondo + dibujo, false);                                                                       // App Store y web
  await foto('fondo.png', fondo, false);                                                                                // ícono adaptable de Android: fondo...
  await foto('frente.png', `<g transform="translate(190 190) scale(.63)">${dibujo}</g>`, true);                           // ...y dibujo dentro de la zona segura
  await b.close();
})();
