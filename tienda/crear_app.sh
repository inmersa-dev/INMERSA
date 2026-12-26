#!/usr/bin/env bash
# Crea la app de Android de prueba. Necesita node, java 21, python3 con Pillow y el SDK de Android (ANDROID_HOME).
set -euo pipefail
cd "$(dirname "$0")"
python3 crear_copia.py
python3 preparar_android.py config
cd app
npm ci --no-audit --no-fund
[ -d android ] || npx cap add android
npx cap sync android
python3 ../preparar_android.py android
if [ "${1:-}" = "--sin-compilar" ]; then echo "Proyecto listo en tienda/app/android"; exit 0; fi
cd android
./gradlew assembleDebug
cp app/build/outputs/apk/debug/app-debug.apk ../../serpiente-prueba.apk
echo "App lista: tienda/serpiente-prueba.apk"
