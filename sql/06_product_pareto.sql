-- Análisis de Pareto (80/20): qué productos concentran el 80% del ingreso.
WITH product_revenue AS (
    SELECT p.product_id, p.product_name, p.category,
           ROUND(SUM(i.quantity * i.unit_price), 2) AS revenue
    FROM order_items i
    JOIN orders o   ON o.order_id = i.order_id AND o.status = 'completed'
    JOIN products p ON p.product_id = i.product_id
    GROUP BY p.product_id, p.product_name, p.category
),
ranked AS (
    SELECT *,
           SUM(revenue) OVER (ORDER BY revenue DESC ROWS UNBOUNDED PRECEDING) AS cumulative_revenue,
           SUM(revenue) OVER ()                                              AS total_revenue
    FROM product_revenue
)
SELECT product_id, product_name, category, revenue,
       ROUND(100.0 * cumulative_revenue / total_revenue, 1) AS cumulative_pct,
       CASE WHEN 100.0 * (cumulative_revenue - revenue) / total_revenue < 80 THEN 'A (Top 80%)'
            WHEN 100.0 * (cumulative_revenue - revenue) / total_revenue < 95 THEN 'B'
            ELSE 'C' END AS abc_class
FROM ranked
ORDER BY revenue DESC;
