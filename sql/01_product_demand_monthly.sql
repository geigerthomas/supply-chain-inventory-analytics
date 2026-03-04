DROP VIEW IF EXISTS vw_product_demand_monthly;

CREATE VIEW vw_product_demand_monthly AS
SELECT
  p.product_id,
  p.product_name,
  strftime('%Y-%m', o.order_date) AS order_month,
  SUM(o.quantity) AS units_sold,
  SUM(o.revenue_net) AS revenue_net
FROM vw_order_enriched o
JOIN dim_products p
  ON o.product_id = p.product_id
GROUP BY
  p.product_id,
  p.product_name,
  strftime('%Y-%m', o.order_date)
ORDER BY
  p.product_id,
  order_month;