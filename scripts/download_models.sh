#!/usr/bin/env bash
# Downloads the FastText language-identification model (lid.176.bin, ~131 MB)
# into ./api/ so the API can use it for high-accuracy language detection.
#
# Usage:  ./scripts/download_models.sh
#
# The NLLB model itself (facebook/nllb-200-distilled-600M, ~2.5 GB) is fetched
# automatically by HuggingFace `transformers` on the first request — you do not
# need to download it manually.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
TARGET="${PROJECT_ROOT}/api/lid.176.bin"
URL="https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.bin"

if [[ -f "${TARGET}" ]]; then
  echo "[ok] FastText model already present at ${TARGET}"
  exit 0
fi

echo "[..] Downloading FastText language-id model (~131 MB)"
echo "     from ${URL}"
echo "     to   ${TARGET}"

if command -v curl >/dev/null 2>&1; then
  curl -L --fail --progress-bar -o "${TARGET}" "${URL}"
elif command -v wget >/dev/null 2>&1; then
  wget -O "${TARGET}" "${URL}"
else
  echo "[err] Neither curl nor wget is installed. Install one and retry."
  exit 1
fi

echo "[ok] Saved to ${TARGET}"
