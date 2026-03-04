DROP VIEW IF EXISTS vw_abc_products;

CREATE VIEW vw_abc_products AS
WITH prod_rev AS (
  SELECT
    product_id,
    product_name,
    SUM(revenue_net) AS total_revenue
  FROM vw_product_demand_monthly
  GROUP BY product_id, product_name
),
ranked AS (
  SELECT
    *,
    SUM(total_revenue) OVER () AS grand_total_revenue,
    SUM(total_revenue) OVER (ORDER BY total_revenue DESC
                              ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
      AS cumulative_revenue
  FROM prod_rev
),
scored AS (
  SELECT
    *,
    cumulative_revenue * 1.0 / grand_total_revenue AS cumulative_share
  FROM ranked
)
SELECT
  product_id,
  product_name,
  total_revenue,
  ROUND(cumulative_share, 4) AS cumulative_share,
  CASE
    WHEN cumulative_share <= 0.80 THEN 'A'
    WHEN cumulative_share <= 0.95 THEN 'B'
    ELSE 'C'
  END AS abc_class
FROM scored
ORDER BY total_revenue DESC;