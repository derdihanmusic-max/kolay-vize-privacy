#!/usr/bin/env bash
# Video motoru v2 kurulumu (her yeni oturumda bir kez). Ağ, oturumun proxy CA'sıyla çalışır.
set -euo pipefail
pip install -q --break-system-packages pillow numpy scipy piper-tts faster-whisper
M="$HOME/.cache/piper"; mkdir -p "$M"
U="https://huggingface.co/rhasspy/piper-voices/resolve/main/tr/tr_TR/dfki/medium"
[ -s "$M/tr_TR-dfki-medium.onnx" ] || curl -sfL -o "$M/tr_TR-dfki-medium.onnx" "$U/tr_TR-dfki-medium.onnx"
[ -s "$M/tr_TR-dfki-medium.onnx.json" ] || curl -sfL -o "$M/tr_TR-dfki-medium.onnx.json" "$U/tr_TR-dfki-medium.onnx.json"
echo "Merhaba." | python3 -m piper -m "$M/tr_TR-dfki-medium.onnx" -f /tmp/v2_deneme.wav >/dev/null 2>&1
echo "v2 hazır: $(ls -la "$M/tr_TR-dfki-medium.onnx" | awk '{print $5}') bayt ses modeli"
