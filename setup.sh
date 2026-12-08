#!/bin/sh
# Instala dependências e baixa a voz (rodar uma vez, na raiz do repositório)
set -e
pip install -q -r requirements.txt
[ -f kokoro.onnx ] || curl -sL -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
[ -f voices.bin ]  || curl -sL -o voices.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
which ffmpeg >/dev/null || echo "Atenção: instale o ffmpeg"
echo "pronto"
