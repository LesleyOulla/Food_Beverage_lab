USE DATABASE ANYCOMPANY_LAB;
-- Impact des promotions sur les ventes

WITH sales AS (
    SELECT *
    FROM SILVER.financial_transactions_clean
    WHERE transaction_type = 'Sale'
),

joined AS (
    SELECT
        s.transaction_id,
        s.amount,
        s.region,
        s.transaction_date,
        p.promotion_id,
        p.discount_percentage
    FROM sales s
    LEFT JOIN SILVER.promotions_clean p
        ON s.region = p.region
       AND s.transaction_date BETWEEN p.start_date AND p.end_date
)

SELECT
    CASE WHEN promotion_id IS NULL THEN 'No Promo' ELSE 'Promo' END AS promo_flag,
    COUNT(*) AS transactions,
    SUM(amount) AS total_sales,
    AVG(amount) AS avg_sales,
    AVG(discount_percentage) AS avg_discount
FROM joined
GROUP BY 1;