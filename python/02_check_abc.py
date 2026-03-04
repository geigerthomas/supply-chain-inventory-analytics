import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query("""
SELECT abc_class, COUNT(*) AS products
FROM vw_abc_products
GROUP BY abc_class
ORDER BY abc_class;
""", conn)

conn.close()
print(df.to_string(index=False))