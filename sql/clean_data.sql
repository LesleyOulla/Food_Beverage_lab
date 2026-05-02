-- TABLE ANALYTIQUE CENTRALE
USE DATABASE ANYCOMPANY_LAB;
CREATE OR REPLACE TABLE SILVER.sales_enriched AS
WITH sales AS (
    SELECT *
    FROM SILVER.financial_transactions_clean
    WHERE transaction_type = 'Sale'
)

SELECT
    s.transaction_id,
    s.transaction_date,
    YEAR(s.transaction_date) AS year,
    MONTH(s.transaction_date) AS month,
    s.region,
    s.amount,

    COUNT(p.promotion_id) AS nb_promos,
    CASE WHEN COUNT(p.promotion_id) > 0 THEN 1 ELSE 0 END AS has_promo,
    AVG(p.discount_percentage) AS avg_discount

FROM sales s
LEFT JOIN SILVER.promotions_clean p
    ON s.region = p.region
   AND s.transaction_date BETWEEN p.start_date AND p.end_date

GROUP BY ALL;

SELECT
    MIN(transaction_date),
    MAX(transaction_date)
FROM SILVER.FINANCIAL_TRANSACTIONS_CLEAN
WHERE transaction_type = 'Sale';

SELECT
    MIN(start_date),
    MAX(end_date)
FROM SILVER.PROMOTIONS_CLEAN;