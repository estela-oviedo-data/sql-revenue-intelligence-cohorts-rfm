"""Ejecuta todos los análisis SQL y exporta los resultados a CSV.

Uso:
    python run_analysis.py
"""
from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

from data.generate_data import build

ROOT = Path(__file__).resolve().parent
DB = ROOT / "data" / "revenue.db"
SQL_DIR = ROOT / "sql"
OUT = ROOT / "outputs"


def run_query(con: sqlite3.Connection, sql_file: Path) -> tuple[list[str], list[tuple]]:
    cur = con.execute(sql_file.read_text(encoding="utf-8"))
    headers = [c[0] for c in cur.description]
    return headers, cur.fetchall()


def main() -> None:
    if not DB.exists():
        build(DB)
    OUT.mkdir(exist_ok=True)
    con = sqlite3.connect(DB)
    for sql_file in sorted(SQL_DIR.glob("0[2-9]_*.sql")):
        headers, rows = run_query(con, sql_file)
        target = OUT / f"{sql_file.stem}.csv"
        with target.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow(headers)
            writer.writerows(rows)
        print(f"✔ {sql_file.name:<32} {len(rows):>6} filas → {target.relative_to(ROOT)}")
    con.close()


if __name__ == "__main__":
    main()
