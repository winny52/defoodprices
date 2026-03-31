SELECT
    DATE_TRUNC('month', f.date::date) as report_month,
    c.commodity,
    m.county,
    AVG(f.price_kes) as avg_monthly_price,
    AVG(f.price_per_kg) as avg_kg_price
FROM {{ source('public', 'fact_prices') }} f
JOIN {{ source('public', 'dim_commodity') }} c ON f.commodity_id = c.commodity_id
JOIN {{ source('public', 'dim_market') }} m ON f.market_id = m.market_id
GROUP BY 1, 2, 3