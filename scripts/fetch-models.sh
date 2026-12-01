#!/usr/bin/env bash
# Vosk ses tanıma modellerini indirir ve uygulamanın beklediği .tar.gz biçimine çevirir.
# Kullanım: npm run models   (çıktı: models/tr.tar.gz, models/en.tar.gz)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p models
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
fetch() {  # $1 = kısa ad, $2 = model adı
  local out="models/$1.tar.gz"
  if [ -f "$out" ]; then echo "$out zaten var"; return; fi
  curl -fL --retry 3 -o "$TMP/$2.zip" "https://alphacephei.com/vosk/models/$2.zip"
  unzip -q "$TMP/$2.zip" -d "$TMP"
  tar -C "$TMP" -czf "$out" "$2"
  echo "$out hazır ($(du -h "$out" | cut -f1))"
}
fetch tr vosk-model-small-tr-0.3
fetch en vosk-model-small-en-us-0.15
