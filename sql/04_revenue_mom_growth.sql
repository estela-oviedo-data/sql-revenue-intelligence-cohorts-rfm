-- Ingresos mensuales, crecimiento MoM, promedio móvil de 3 meses y acumulado anual (YTD).
WITH monthly AS (
    SELECT order_month,
           ROUND(SUM(revenue), 2)        AS revenue,
           COUNT(DISTINCT customer_id)   AS buyers,
           COUNT(*)                      AS orders
    FROM v_order_revenue
    GROUP BY order_month
)
SELECT order_month,
       revenue,
       buyers,
       orders,
       ROUND(revenue / orders, 2) AS aov,
       LAG(revenue) OVER (ORDER BY order_month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY order_month))
             / LAG(revenue) OVER (ORDER BY order_month), 1) AS mom_growth_pct,
       ROUND(AVG(revenue) OVER (ORDER BY order_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3m,
       ROUND(SUM(revenue) OVER (PARTITION BY substr(order_month, 1, 4) ORDER BY order_month), 2) AS revenue_ytd
FROM monthly
ORDER BY order_month;
