#!/usr/bin/env bash
# Richtet die Spracherkennung ein und gibt den Python-Pfad aus. Mehrfach ausführen schadet nicht.
set -euo pipefail
V="${HOME}/.content-team-venv"
command -v ffmpeg >/dev/null || { echo "ffmpeg fehlt" >&2; exit 1; }
[ -x "$V/bin/python" ] || python3 -m venv "$V"
"$V/bin/python" -c 'import faster_whisper' 2>/dev/null || "$V/bin/pip" install -q faster-whisper numpy >&2
echo "$V/bin/python"
