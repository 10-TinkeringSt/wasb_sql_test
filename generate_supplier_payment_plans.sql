-- splits each invoice evenly across the months up to its due date (last
-- payment absorbs any rounding), then combines payments per supplier/month

WITH invoice_plan AS (
    SELECT
        i.supplier_id,
        i.due_date,
        i.invoice_ammount,
        date_diff('month', date_trunc('month', CURRENT_DATE), date_trunc('month', i.due_date)) + 1 AS num_months
    FROM memory.default.invoice i
),
invoice_schedule AS (
    SELECT
        ip.supplier_id,
        last_day_of_month(date_add('month', seq.k, CURRENT_DATE)) AS payment_date,
        CASE
            WHEN seq.k = ip.num_months - 1
                THEN ip.invoice_ammount - round(ip.invoice_ammount / ip.num_months, 2) * (ip.num_months - 1)
            ELSE round(ip.invoice_ammount / ip.num_months, 2)
        END AS payment_amount
    FROM invoice_plan ip
    CROSS JOIN UNNEST(sequence(0, CAST(ip.num_months - 1 AS INTEGER))) AS seq(k)
),
supplier_monthly AS (
    SELECT
        supplier_id,
        payment_date,
        SUM(payment_amount) AS payment_amount
    FROM invoice_schedule
    GROUP BY supplier_id, payment_date
),
supplier_totals AS (
    SELECT supplier_id, SUM(invoice_ammount) AS total_invoiced
    FROM memory.default.invoice
    GROUP BY supplier_id
)
SELECT
    sm.supplier_id,
    s.name AS supplier_name,
    CAST(sm.payment_amount AS DECIMAL(8, 2)) AS payment_amount,
    CAST(
        st.total_invoiced - SUM(sm.payment_amount) OVER (
            PARTITION BY sm.supplier_id ORDER BY sm.payment_date
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS DECIMAL(8, 2)
    ) AS balance_outstanding,
    sm.payment_date
FROM supplier_monthly sm
JOIN memory.default.supplier s ON sm.supplier_id = s.supplier_id
JOIN supplier_totals st ON sm.supplier_id = st.supplier_id
ORDER BY sm.supplier_id, sm.payment_date;
