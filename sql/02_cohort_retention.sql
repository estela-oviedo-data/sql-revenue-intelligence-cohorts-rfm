-- Retención por cohorte mensual: % de clientes de cada cohorte que vuelve a comprar N meses después.
-- Técnicas: CTEs encadenadas, FIRST_VALUE implícito con MIN, aritmética de meses, FIRST_VALUE window.
WITH first_purchase AS (
    SELECT customer_id,
           MIN(order_month) AS cohort_month
    FROM v_order_revenue
    GROUP BY customer_id
),
activity AS (
    SELECT DISTINCT r.customer_id,
           f.cohort_month,
           (CAST(substr(r.order_month, 1, 4) AS INTEGER) - CAST(substr(f.cohort_month, 1, 4) AS INTEGER)) * 12
         + (CAST(substr(r.order_month, 6, 2) AS INTEGER) - CAST(substr(f.cohort_month, 6, 2) AS INTEGER)) AS month_number
    FROM v_order_revenue r
    JOIN first_purchase f USING (customer_id)
),
cohort_counts AS (
    SELECT cohort_month, month_number, COUNT(*) AS active_customers
    FROM activity
    GROUP BY cohort_month, month_number
)
SELECT cohort_month,
       month_number,
       active_customers,
       FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_number) AS cohort_size,
       ROUND(100.0 * active_customers
             / FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_number), 1) AS retention_pct
FROM cohort_counts
WHERE month_number <= 12
ORDER BY cohort_month, month_number;
