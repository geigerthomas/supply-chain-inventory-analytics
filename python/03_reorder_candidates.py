import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"

conn = sqlite3.connect(DB_PATH)


demand = pd.read_sql_query("""
SELECT
  product_id,
  product_name,
  order_month,
  units_sold,
  revenue_net
FROM vw_product_demand_monthly;
""", conn)


abc = pd.read_sql_query("""
SELECT product_id, abc_class, total_revenue
FROM vw_abc_products;
""", conn)

conn.close()


agg = demand.groupby(["product_id", "product_name"]).agg(
    active_months=("order_month", "nunique"),
    avg_units_per_month=("units_sold", "mean"),
    std_units_per_month=("units_sold", "std"),
    avg_revenue_per_month=("revenue_net", "mean"),
).reset_index()


agg["std_units_per_month"] = agg["std_units_per_month"].fillna(0.0)


agg["cv_units"] = (agg["std_units_per_month"] / agg["avg_units_per_month"]).replace([pd.NA, pd.NaT], 0.0)
agg["cv_units"] = agg["cv_units"].fillna(0.0)


df = agg.merge(abc, on="product_id", how="left")


df["rank_units"] = df["avg_units_per_month"].rank(pct=True)
df["rank_revenue"] = df["avg_revenue_per_month"].rank(pct=True)
df["rank_volatility"] = df["cv_units"].rank(pct=True)


abc_weight = {"A": 1.0, "B": 0.6, "C": 0.3}
df["abc_weight"] = df["abc_class"].map(abc_weight).fillna(0.3)


df["reorder_priority_score"] = (
    (0.45 * df["rank_units"] + 0.35 * df["rank_revenue"] + 0.20 * df["rank_volatility"])
    * df["abc_weight"] * 100
).round(2)


top = df.sort_values("reorder_priority_score", ascending=False).head(20)[
    ["abc_class", "product_name", "active_months", "avg_units_per_month", "std_units_per_month",
     "cv_units", "avg_revenue_per_month", "reorder_priority_score"]
]

print("=== Top 20 Reorder Candidates (Scoring) ===")
print(top.to_string(index=False))


out_path = ROOT / "data" / "processed" / "reorder_candidates_top20.csv"
top.to_csv(out_path, index=False)
print(f"\n✅ Saved: {out_path}")