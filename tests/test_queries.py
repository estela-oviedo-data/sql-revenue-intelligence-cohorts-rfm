import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from data.generate_data import build  # noqa: E402
from run_analysis import run_query  # noqa: E402


@pytest.fixture(scope="module")
def con(tmp_path_factory):
    db = build(tmp_path_factory.mktemp("db") / "test.db", n_customers=300)
    c = sqlite3.connect(db)
    yield c
    c.close()


def test_cohort_month_zero_is_100_percent(con):
    headers, rows = run_query(con, ROOT / "sql" / "02_cohort_retention.sql")
    idx_m, idx_pct = headers.index("month_number"), headers.index("retention_pct")
    assert all(r[idx_pct] == 100.0 for r in rows if r[idx_m] == 0)


def test_rfm_scores_in_range(con):
    headers, rows = run_query(con, ROOT / "sql" / "03_rfm_segmentation.sql")
    for col in ("r_score", "f_score", "m_score"):
        i = headers.index(col)
        assert all(1 <= r[i] <= 5 for r in rows)


def test_pareto_ends_at_100(con):
    headers, rows = run_query(con, ROOT / "sql" / "06_product_pareto.sql")
    assert rows[-1][headers.index("cumulative_pct")] == pytest.approx(100.0, abs=0.1)


def test_monthly_revenue_matches_total(con):
    _, rows = run_query(con, ROOT / "sql" / "04_revenue_mom_growth.sql")
    total = con.execute("SELECT SUM(revenue) FROM v_order_revenue").fetchone()[0]
    assert sum(r[1] for r in rows) == pytest.approx(total, rel=1e-6)
