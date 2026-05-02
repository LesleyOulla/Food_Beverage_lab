USE DATABASE ANYCOMPANY_LAB;
-- Performance marketing

SELECT
    campaign_name,
    campaign_type,
    region,
    budget,
    reach,
    conversion_rate,
    (reach * conversion_rate) AS conversions,
    budget / NULLIF(reach * conversion_rate,0) AS cost_per_conversion
FROM SILVER.marketing_campaigns_clean
ORDER BY cost_per_conversion ASC;