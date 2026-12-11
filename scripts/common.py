"""Gemeinsame Hilfsfunktionen für alle Skripte."""
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "companies.db"
QUEUE_PATH = ROOT / "work_queue.csv"

try:
    import yaml
except ImportError:
    sys.exit("PyYAML fehlt: pip install pyyaml")


def taxonomy():
    with open(ROOT / "taxonomy.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def read_jsonl(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                print(f"  {path.name}:{i} kein gültiges JSON ({e})")
    return rows


def norm_id(company_id):
    cid = (company_id or "").strip().lower()
    for p in ("https://", "http://"):
        if cid.startswith(p):
            cid = cid[len(p):]
    if cid.startswith("www."):
        cid = cid[4:]
    return cid.split("/")[0]
