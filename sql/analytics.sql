-- 1. Total monthly cloud expenditure
SELECT
    SUM(CAST(estimated_monthly_cost_usd AS REAL))
    AS total_monthly_cost
FROM cloud_resources;

-- 2. Find potentially idle resources
SELECT
    resource_id,
    cpu_avg_percent,
    memory_avg_percent,
    estimated_monthly_cost_usd
FROM cloud_resources
WHERE CAST(cpu_avg_percent AS REAL) < 5
AND CAST(memory_avg_percent AS REAL) < 15
AND CAST(last_used_days_ago AS INTEGER) >= 7;

-- 3. Estimated cost of idle candidates
SELECT
    SUM(CAST(estimated_monthly_cost_usd AS REAL))
    AS potential_monthly_savings
FROM cloud_resources
WHERE recommendation = 'IDLE_CANDIDATE';

-- 4. Find the most expensive resources
SELECT
    resource_id,
    estimated_monthly_cost_usd
FROM cloud_resources
ORDER BY CAST(estimated_monthly_cost_usd AS REAL) DESC
LIMIT 5;

-- 5. Cost by environment
SELECT
    environment,
    SUM(CAST(estimated_monthly_cost_usd AS REAL))
    AS total_cost
FROM cloud_resources
GROUP BY environment;

-- CLOUDOPT DATA WAREHOUSE

CREATE TABLE IF NOT EXISTS dim_resource (
    resource_key INTEGER PRIMARY KEY,
    resource_id TEXT UNIQUE,
    resource_type TEXT,
    environment TEXT
);

CREATE TABLE IF NOT EXISTS dim_provider (
    provider_key INTEGER PRIMARY KEY,
    provider_name TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_region (
    region_key INTEGER PRIMARY KEY,
    region_name TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_key INTEGER PRIMARY KEY,
    usage_date TEXT
);

CREATE TABLE IF NOT EXISTS fact_cloud_usage (
    usage_key INTEGER PRIMARY KEY,
    resource_key INTEGER,
    provider_key INTEGER,
    region_key INTEGER,
    date_key INTEGER,
    cpu_usage REAL,
    memory_usage REAL,
    monthly_cost REAL,
    FOREIGN KEY(resource_key) REFERENCES dim_resource(resource_key),
    FOREIGN KEY(provider_key) REFERENCES dim_provider(provider_key),
    FOREIGN KEY(region_key) REFERENCES dim_region(region_key),
    FOREIGN KEY(date_key) REFERENCES dim_date(date_key)
);