import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

input_file = BASE_DIR / "data" / "cloud_resources.csv"
output_file = BASE_DIR / "data" / "cleaned_resources.csv"

print("====================================")
print("       CLOUDOPT DATA CLEANING")
print("====================================")

cleaned_data = []
seen_ids = set()

with open(input_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:

        # Remove duplicate resources
        resource_id = row["resource_id"].strip()

        if not resource_id or resource_id in seen_ids:
            continue

        seen_ids.add(resource_id)

        # Convert numeric fields
        try:
            cpu = float(row["cpu_avg_percent"])
            memory = float(row["memory_avg_percent"])
            hours = float(row["running_hours_30d"])
            hourly_cost = float(row["hourly_cost_usd"])
            monthly_cost = float(row["estimated_monthly_cost_usd"])
            last_used = int(row["last_used_days_ago"])

        except (ValueError, TypeError):
            print("Invalid record skipped:", resource_id)
            continue

        # Validate data
        if not (0 <= cpu <= 100 and 0 <= memory <= 100):
            print("Invalid utilization:", resource_id)
            continue

        if hours < 0 or hours > 720:
            print("Invalid running hours:", resource_id)
            continue

        if hourly_cost < 0 or monthly_cost < 0 or last_used < 0:
            print("Invalid cost or usage:", resource_id)
            continue

        # Identify low-utilization candidates
        if cpu < 5 and memory < 15 and last_used >= 7:
            recommendation = "IDLE_CANDIDATE"
        else:
            recommendation = "ACTIVE_OR_REVIEW"

        row["resource_id"] = resource_id
        row["recommendation"] = recommendation

        cleaned_data.append(row)

# Save cleaned data
if cleaned_data:
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=cleaned_data[0].keys()
        )
        writer.writeheader()
        writer.writerows(cleaned_data)

print("\nData cleaning completed!")
print("Valid records:", len(cleaned_data))

idle_count = sum(
    1 for row in cleaned_data
    if row["recommendation"] == "IDLE_CANDIDATE"
)

print("Idle candidates:", idle_count)
print("Other resources:", len(cleaned_data) - idle_count)
print("Output saved:", output_file)