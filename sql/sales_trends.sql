-- Analyse des ventes dans le temps
USE DATABASE ANYCOMPANY_LAB;

SELECT
    DATE_TRUNC('MONTH', transaction_date) AS month,
    region,
    COUNT(*) AS nb_transactions,
    SUM(amount) AS total_sales,
    AVG(amount) AS avg_basket
FROM SILVER.financial_transactions_clean
WHERE transaction_type = 'Sale'
GROUP BY 1,2
ORDER BY 1,2;

