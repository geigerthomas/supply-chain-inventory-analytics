import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"

sql_files = [
    ROOT / "sql" / "01_product_demand_monthly.sql",
    ROOT / "sql" / "02_abc_products.sql"
]

conn = sqlite3.connect(DB_PATH)
try:
    for sql_file in sql_files:
        conn.executescript(sql_file.read_text(encoding="utf-8"))
        print(f"✅ Applied: {sql_file.name}")
    conn.commit()
finally:
    conn.close()