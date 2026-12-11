#!/usr/bin/env bash
# Lässt Claude Code ohne Aufsicht Runde für Runde arbeiten, bis keine Zelle mehr offen ist.
# Jede Runde ist eine frische Session; der Zustand liegt in den Dateien.
#
#   bash scripts/run_loop.sh            # bis die Warteschlange leer ist
#   bash scripts/run_loop.sh 5          # höchstens 5 Runden
#
# Stoppen: Strg+C (die laufende Runde wird abgebrochen, der letzte Commit bleibt erhalten).

set -u
cd "$(dirname "$0")/.."
MAX_ROUNDS="${1:-1000}"
PROMPT='Lies CLAUDE.md und progress.md. Arbeite die nächsten 2 bis 4 offenen Zellen aus work_queue.csv nach dem Ablauf in CLAUDE.md vollständig ab (sammeln, zusammenführen, anreichern, verifizieren, Status setzen, validieren, committen, progress.md fortschreiben). Danach beende die Session.'

mkdir -p logs
for ((i = 1; i <= MAX_ROUNDS; i++)); do
  if ! grep -q ',open,' work_queue.csv; then
    echo "Keine offenen Zellen mehr. Fertig."
    break
  fi
  echo "=== Runde $i – $(date '+%F %T') ==="
  claude -p "$PROMPT" 2>&1 | tee "logs/round_$(printf '%04d' "$i").log"
  python3 scripts/status.py | head -n 3
  sleep 5
done
