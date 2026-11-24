"""Genera una base SQLite realista de e-commerce para el análisis.

Uso:
    python data/generate_data.py            # crea data/revenue.db
    python data/generate_data.py --customers 5000
"""
from __future__ import annotations

import argparse
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "sql" / "01_schema.sql"

COUNTRIES = ["Argentina", "Mexico", "Colombia", "Chile", "Spain", "Peru", "Uruguay"]
CHANNELS = ["Organic", "Paid Search", "Social", "Email", "Referral"]
CATEGORIES = {
    "Electronics": (80, 900),
    "Home": (15, 250),
    "Books": (8, 60),
    "Beauty": (10, 120),
    "Sports": (20, 400),
}


def build(db_path: Path, n_customers: int = 2000, seed: int = 42) -> Path:
    rnd = random.Random(seed)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()
    con = sqlite3.connect(db_path)
    con.executescript(SCHEMA.read_text(encoding="utf-8"))

    # Productos
    products = []
    pid = 1
    for cat, (lo, hi) in CATEGORIES.items():
        for i in range(12):
            products.append((pid, f"{cat} Item {i + 1:02d}", cat, round(rnd.uniform(lo, hi), 2)))
            pid += 1
    con.executemany("INSERT INTO products VALUES (?,?,?,?)", products)

    # Clientes y pedidos (24 meses)
    start = date(2024, 11, 1)
    order_id = 1
    item_id = 1
    customers, orders, items = [], [], []
    for cid in range(1, n_customers + 1):
        signup = start + timedelta(days=rnd.randint(0, 700))
        customers.append((cid, f"customer{cid}@example.com", rnd.choice(COUNTRIES),
                          rnd.choice(CHANNELS), signup.isoformat()))
        loyalty = rnd.random()  # propensión a recomprar
        current = signup
        while current <= date(2026, 10, 31):
            status = "cancelled" if rnd.random() < 0.05 else "completed"
            orders.append((order_id, cid, current.isoformat(), status))
            for _ in range(rnd.randint(1, 4)):
                p = rnd.choice(products)
                items.append((item_id, order_id, p[0], rnd.randint(1, 3), p[3]))
                item_id += 1
            order_id += 1
            if rnd.random() > loyalty * 0.92:
                break
            current += timedelta(days=rnd.randint(7, 120))

    con.executemany("INSERT INTO customers VALUES (?,?,?,?,?)", customers)
    con.executemany("INSERT INTO orders VALUES (?,?,?,?)", orders)
    con.executemany("INSERT INTO order_items VALUES (?,?,?,?,?)", items)
    con.commit()
    con.close()
    return db_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--customers", type=int, default=2000)
    ap.add_argument("--db", default=str(ROOT / "data" / "revenue.db"))
    args = ap.parse_args()
    path = build(Path(args.db), args.customers)
    print(f"Base creada: {path}")
