#!/usr/bin/env bash
# Prepara el entorno para generar vídeos: Piper (voz gratis y local) + la voz es_ES-davefx-medium.
set -e
cd "$(dirname "$0")"
pip install -q --break-system-packages piper-tts numpy 2>/dev/null || pip install -q piper-tts numpy
mkdir -p voices
B=https://raw.githubusercontent.com/aalonsopuig/Inmoov_ROS2/HEAD/piper
[ -s voices/es_ES-davefx-medium.onnx ] || curl -sL -o voices/es_ES-davefx-medium.onnx $B/es_ES-davefx-medium.onnx
[ -s voices/es_ES-davefx-medium.onnx.json ] || curl -sL -o voices/es_ES-davefx-medium.onnx.json $B/es_ES-davefx-medium.onnx.json
node -e "require('playwright')" && echo "Listo: python3 build.py specs/<semana>.json"
