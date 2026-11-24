-- Segmentación RFM (Recencia, Frecuencia, Monto) con NTILE y reglas de negocio.
WITH params AS (
    SELECT DATE('2026-11-01') AS ref_date
),
base AS (
    SELECT r.customer_id,
           CAST(julianday(p.ref_date) - julianday(MAX(r.order_date)) AS INTEGER) AS recency_days,
           COUNT(*)                     AS frequency,
           ROUND(SUM(r.revenue), 2)     AS monetary
    FROM v_order_revenue r CROSS JOIN params p
    GROUP BY r.customer_id
),
scored AS (
    SELECT *,
           6 - NTILE(5) OVER (ORDER BY recency_days) AS r_score,   -- menos días = mejor
           NTILE(5) OVER (ORDER BY frequency)       AS f_score,
           NTILE(5) OVER (ORDER BY monetary)        AS m_score
    FROM base
)
SELECT customer_id, recency_days, frequency, monetary, r_score, f_score, m_score,
       CASE
           WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
           WHEN r_score >= 3 AND f_score >= 3                  THEN 'Loyal'
           WHEN r_score >= 4 AND f_score <= 2                  THEN 'New / Promising'
           WHEN r_score <= 2 AND f_score >= 3                  THEN 'At Risk'
           WHEN r_score <= 2 AND f_score <= 2                  THEN 'Hibernating'
           ELSE 'Need Attention'
       END AS segment
FROM scored
ORDER BY monetary DESC;
