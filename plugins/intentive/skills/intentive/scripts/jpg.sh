#!/bin/zsh
# Versão Mac de jpg.ps1: converte imagens para JPG redimensionado (sips, nativo do macOS).
# Uso: zsh jpg.sh <arquivo ou pasta ou curinga entre aspas> <pasta destino> [largura=2000] [qualidade=82]
src="$1"; dst="$2"; w="${3:-2000}"; q="${4:-82}"
mkdir -p "$dst"
if [[ -d "$src" ]]; then files=("$src"/*(.N)); else files=(${~src}); fi
for f in $files; do
  sips -s format jpeg -s formatOptions "$q" --resampleWidth "$w" "$f" --out "$dst/${${f:t}:r}.jpg" >/dev/null
done
for f in "$dst"/*.jpg(N); do echo "${f:t}  $(( $(stat -f%z "$f") / 1024 )) KB"; done
