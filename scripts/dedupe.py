"""Findet mögliche Dubletten über ähnliche Namen (verschiedene Domains, gleiche Firma).
Schreibt Verdachtsfälle nach staging/dedupe_candidates.md. Zusammenführen entscheidet ein Mensch oder der Orchestrator.
"""
import re
from difflib import SequenceMatcher
from common import ROOT, db

SUFFIX = re.compile(r"\b(co|ltd|limited|inc|corp|corporation|pte|plc|gmbh|ag|group|holdings?|bhd|sdn|tbk|pt|kk|k\.k\.|jsc|company)\b\.?", re.I)


def clean(name):
    n = SUFFIX.sub(" ", name.lower())
    return re.sub(r"[^a-z0-9]+", " ", n).strip()


if __name__ == "__main__":
    con = db()
    rows = [(r["company_id"], r["name_en"]) for r in con.execute("SELECT company_id, name_en FROM companies WHERE status!='excluded'")]
    cleaned = [(cid, name, clean(name)) for cid, name in rows]
    by_first = {}
    for item in cleaned:
        key = item[2][:3]
        by_first.setdefault(key, []).append(item)
    pairs = []
    for group in by_first.values():
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a, b = group[i], group[j]
                ratio = SequenceMatcher(None, a[2], b[2]).ratio()
                if ratio >= 0.88:
                    pairs.append((ratio, a, b))
    pairs.sort(reverse=True)
    out = ROOT / "staging" / "dedupe_candidates.md"
    lines = ["# Mögliche Dubletten", ""]
    lines += [f"- {r:.2f}  {a[1]} ({a[0]})  <->  {b[1]} ({b[0]})" for r, a, b in pairs]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(pairs)} Verdachtsfälle -> {out.relative_to(ROOT)}")
