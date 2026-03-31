-- 1. Dimension: Markets
CREATE TABLE IF NOT EXISTS dim_market (
    market_id SERIAL PRIMARY KEY,
    market_name VARCHAR(100),
    county VARCHAR(100), -- admin1 in your raw data
    latitude DECIMAL(9,6),
    longitude DECIMAL(9,6)
);

-- 2. Dimension: Commodities
CREATE TABLE IF NOT EXISTS dim_commodity (
    commodity_id SERIAL PRIMARY KEY,
    commodity_name VARCHAR(100),
    category VARCHAR(50) -- e.g., Cereals, Tubers
);

-- 3. Fact Table: Prices (The Core)
CREATE TABLE IF NOT EXISTS fact_prices (
    fact_id SERIAL PRIMARY KEY,
    date DATE,
    market_id INT REFERENCES dim_market(market_id),
    commodity_id INT REFERENCES dim_commodity(commodity_id),
    price_kes DECIMAL(12,2),
    price_per_kg DECIMAL(12,2),
    is_incremental BOOLEAN DEFAULT FALSE
);