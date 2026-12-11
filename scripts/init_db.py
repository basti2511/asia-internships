"""Legt data/companies.db mit allen Tabellen an. Mehrfach ausführbar."""
from common import DB_PATH, db

SCHEMA = """
CREATE TABLE IF NOT EXISTS companies (
    company_id    TEXT PRIMARY KEY,
    name_en       TEXT NOT NULL,
    name_local    TEXT,
    sector        TEXT NOT NULL,
    subsector     TEXT,
    company_type  TEXT NOT NULL,
    size_class    TEXT DEFAULT 'unknown',
    hq_country    TEXT,
    website       TEXT,
    listed_index  TEXT,
    status        TEXT NOT NULL DEFAULT 'candidate',  -- candidate | enriched | verified | scored | excluded
    exclude_reason TEXT,
    confidence    TEXT,
    notes         TEXT,
    created_at    TEXT DEFAULT (date('now')),
    last_verified TEXT
);
CREATE TABLE IF NOT EXISTS locations (
    company_id TEXT NOT NULL REFERENCES companies(company_id),
    country    TEXT NOT NULL,
    city       TEXT,
    function   TEXT,   -- hq | asia_hub | sales | rnd | production | other
    PRIMARY KEY (company_id, country, city)
);
CREATE TABLE IF NOT EXISTS programs (
    company_id         TEXT NOT NULL REFERENCES companies(company_id),
    country            TEXT NOT NULL,
    program_type       TEXT NOT NULL DEFAULT 'internship',
    careers_url        TEXT,
    internship_exists  TEXT DEFAULT 'unknown',
    internship_url     TEXT,
    duration           TEXT,
    paid               TEXT DEFAULT 'unknown',
    work_language      TEXT,
    visa_support       TEXT DEFAULT 'unknown',
    application_window TEXT,
    english_workplace  TEXT DEFAULT 'unknown',
    german_link        TEXT DEFAULT 'unknown',
    confidence         TEXT,
    batch              TEXT,
    verified           INTEGER DEFAULT 0,
    last_checked       TEXT,
    PRIMARY KEY (company_id, country, program_type)
);
CREATE TABLE IF NOT EXISTS sources (
    source_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id TEXT NOT NULL REFERENCES companies(company_id),
    country    TEXT,
    field      TEXT,
    url        TEXT NOT NULL,
    retrieved  TEXT,
    UNIQUE (company_id, country, field, url)
);
CREATE TABLE IF NOT EXISTS scores (
    company_id      TEXT NOT NULL REFERENCES companies(company_id),
    country         TEXT NOT NULL,
    profile_version INTEGER NOT NULL,
    score           INTEGER,
    excluded        INTEGER DEFAULT 0,
    flags           TEXT,
    reason          TEXT,
    PRIMARY KEY (company_id, country, profile_version)
);
CREATE TABLE IF NOT EXISTS rejects (
    file     TEXT,
    payload  TEXT,
    reason   TEXT,
    at       TEXT DEFAULT (datetime('now'))
);
"""

if __name__ == "__main__":
    DB_PATH.parent.mkdir(exist_ok=True)
    con = db()
    con.executescript(SCHEMA)
    con.commit()
    print(f"Datenbank bereit: {DB_PATH}")
