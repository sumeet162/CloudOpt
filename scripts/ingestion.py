import csv
from pathlib import Path

# Get project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input dataset
file_path = BASE_DIR / "data" / "cloud_resources.csv"

print("===================================")
print("       CLOUDOPT DATA INGESTION")
print("===================================")

# Check whether file exists
if not file_path.exists():
    print("Error: Dataset not found!")
    raise SystemExit(1)

# Read cloud resource data
with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    resources = list(reader)

# Display ingestion results
print("Data ingestion completed!")
print("Total records collected:", len(resources))

print("\nCloud Resource Details:")

for resource in resources:
    print(
        resource["resource_id"],
        "| CPU:", resource["cpu_avg_percent"] + "%",
        "| Cost: $", resource["estimated_monthly_cost_usd"]
    )

print("\nData ingestion successful!")