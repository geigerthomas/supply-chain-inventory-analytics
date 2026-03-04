import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM fact_orders;")
print("Order lines:", cur.fetchone()[0])

cur.execute("SELECT COUNT(*) FROM dim_products;")
print("Products:", cur.fetchone()[0])

conn.close()