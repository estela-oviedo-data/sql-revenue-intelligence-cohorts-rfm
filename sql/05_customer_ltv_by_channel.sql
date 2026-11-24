-- LTV histórico por canal de adquisición y país, con ranking dentro de cada canal.
WITH customer_value AS (
    SELECT c.customer_id, c.channel, c.country,
           COALESCE(SUM(r.revenue), 0) AS lifetime_revenue,
           COUNT(r.order_id)           AS lifetime_orders
    FROM customers c
    LEFT JOIN v_order_revenue r ON r.customer_id = c.customer_id
    GROUP BY c.customer_id, c.channel, c.country
),
agg AS (
    SELECT channel, country,
           COUNT(*)                          AS customers,
           ROUND(AVG(lifetime_revenue), 2)   AS avg_ltv,
           ROUND(AVG(lifetime_orders), 2)    AS avg_orders,
           ROUND(100.0 * SUM(lifetime_orders > 1) / COUNT(*), 1) AS repeat_rate_pct
    FROM customer_value
    GROUP BY channel, country
)
SELECT *,
       RANK() OVER (PARTITION BY channel ORDER BY avg_ltv DESC) AS rank_in_channel
FROM agg
ORDER BY channel, rank_in_channel;
