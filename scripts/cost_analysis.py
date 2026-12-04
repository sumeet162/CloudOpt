import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

csv_file = BASE_DIR / "data" / "cleaned_resources.csv"
db_file = BASE_DIR / "data" / "cloudopt.db"
sql_file = BASE_DIR / "sql" / "analytics.sql"

if not csv_file.exists():
    raise FileNotFoundError("Run cleaning.py first!")

# Connect to database
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# Create table
cursor.execute("DROP TABLE IF EXISTS cloud_resources")

cursor.execute("""
CREATE TABLE cloud_resources (
    resource_id TEXT,
    provider TEXT,
    resource_type TEXT,
    region TEXT,
    environment TEXT,
    cpu_avg_percent REAL,
    memory_avg_percent REAL,
    running_hours_30d REAL,
    hourly_cost_usd REAL,
    estimated_monthly_cost_usd REAL,
    last_used_days_ago INTEGER,
    status TEXT,
    recommendation TEXT
)
""")

# Load cleaned CSV into SQLite
with open(csv_file, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = [
        tuple(row.values())
        for row in reader
    ]

cursor.executemany("""
INSERT INTO cloud_resources VALUES (
    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
)
""", rows)

conn.commit()

print("Cloud data loaded into SQLite!")
print("Total records:", len(rows))

# Execute SQL queries
with open(sql_file, encoding="utf-8") as file:
    queries = [
        q.strip() for q in file.read().split(";")
        if q.strip()
    ]

for index, query in enumerate(queries, start=1):
    print(f"\n========== SQL QUERY {index} ==========")

    cursor.execute(query)

    for result in cursor.fetchall():
        print(result)

conn.close()

print("\nCloud cost analysis completed!")