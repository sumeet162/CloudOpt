import csv
import sqlite3
from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).resolve().parent.parent

csv_file = BASE_DIR / "data" / "cleaned_resources.csv"
db_file = BASE_DIR / "data" / "cloudopt.db"

conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# Enable foreign key checking
cursor.execute("PRAGMA foreign_keys = ON")

# Create dimension tables
cursor.executescript("""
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
""")

if not csv_file.exists():
    raise FileNotFoundError("Cleaned dataset not found. Run cleaning.py first.")

# Read cleaned data
with open(csv_file, newline="", encoding="utf-8") as file:
    resources = list(csv.DictReader(file))

# Use today's date for this data snapshot
today = date.today()
date_key = int(today.strftime("%Y%m%d"))

cursor.execute(
    "INSERT OR IGNORE INTO dim_date VALUES (?, ?)",
    (date_key, today.isoformat())
)

# Avoid duplicate fact records when rerunning
cursor.execute("DELETE FROM fact_cloud_usage")

for row in resources:

    # Insert resource dimension
    cursor.execute("""
        INSERT OR IGNORE INTO dim_resource
        (resource_id, resource_type, environment)
        VALUES (?, ?, ?)
    """, (
        row["resource_id"],
        row["resource_type"],
        row["environment"]
    ))

    # Insert provider dimension
    cursor.execute("""
        INSERT OR IGNORE INTO dim_provider (provider_name)
        VALUES (?)
    """, (row["provider"],))

    # Insert region dimension
    cursor.execute("""
        INSERT OR IGNORE INTO dim_region (region_name)
        VALUES (?)
    """, (row["region"],))

    # Get dimension keys
    cursor.execute(
        "SELECT resource_key FROM dim_resource WHERE resource_id = ?",
        (row["resource_id"],)
    )
    resource_key = cursor.fetchone()[0]

    cursor.execute(
        "SELECT provider_key FROM dim_provider WHERE provider_name = ?",
        (row["provider"],)
    )
    provider_key = cursor.fetchone()[0]

    cursor.execute(
        "SELECT region_key FROM dim_region WHERE region_name = ?",
        (row["region"],)
    )
    region_key = cursor.fetchone()[0]

    # Insert into fact table
    cursor.execute("""
        INSERT INTO fact_cloud_usage (
            resource_key, provider_key, region_key,
            date_key, cpu_usage, memory_usage, monthly_cost
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        resource_key,
        provider_key,
        region_key,
        date_key,
        float(row["cpu_avg_percent"]),
        float(row["memory_avg_percent"]),
        float(row["estimated_monthly_cost_usd"])
    ))

conn.commit()

# Display warehouse results
for table in [
    "dim_resource",
    "dim_provider",
    "dim_region",
    "dim_date",
    "fact_cloud_usage"
]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    print(table, ":", cursor.fetchone()[0], "records")

conn.close()

print("\nCloudOpt Data Warehouse loaded successfully!")