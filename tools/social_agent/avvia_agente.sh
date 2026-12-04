#!/usr/bin/env bash
# AVVIA AGENTE SOCIAL FORMbit24 — Mac/Linux
# Basta eseguire questo file: installa tutto quello che serve e genera il report.
set -e
cd "$(dirname "$0")"

echo "== Agente social FORMbit24 =="
if ! python3 -c "import yt_dlp" 2>/dev/null; then
    echo "Installo yt-dlp (serve solo la prima volta)..."
    python3 -m pip install --quiet --user yt-dlp || python3 -m pip install --quiet yt-dlp
fi

python3 formbit24_social_agent.py --max 12

echo ""
echo "Report salvato in: $(pwd)/report.md"
# Apre il report con il visualizzatore predefinito, se possibile
( command -v open >/dev/null && open report.md ) \
    || ( command -v xdg-open >/dev/null && xdg-open report.md ) || true
