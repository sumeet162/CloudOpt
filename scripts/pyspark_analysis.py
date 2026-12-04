from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, avg, count

BASE_DIR = Path(__file__).resolve().parent.parent
input_file = BASE_DIR / "data" / "cleaned_resources.csv"

# Start Spark
spark = SparkSession.builder \
    .appName("CloudOpt Big Data Analysis") \
    .master("local[*]") \
    .getOrCreate()

print("===================================")
print("       CLOUDOPT PYSPARK")
print("===================================")

# Read CSV dataset
df = spark.read.csv(
    str(input_file),
    header=True,
    inferSchema=True
)

print("\nTotal cloud resources:", df.count())

# Display dataset
df.show(truncate=False)

# Find idle candidates
idle_df = df.filter(
    (col("cpu_avg_percent") < 5) &
    (col("memory_avg_percent") < 15) &
    (col("last_used_days_ago") >= 7)
)

print("\nIDLE RESOURCE ANALYSIS")
idle_df.select(
    "resource_id",
    "cpu_avg_percent",
    "memory_avg_percent",
    "estimated_monthly_cost_usd"
).show()

# Calculate potential monthly savings
print("\nPOTENTIAL MONTHLY SAVINGS")

idle_df.select(
    sum("estimated_monthly_cost_usd").alias(
        "potential_monthly_savings"
    )
).show()

# Analyze costs by environment
print("\nCOST BY ENVIRONMENT")

df.groupBy("environment").agg(
    sum("estimated_monthly_cost_usd").alias("total_cost"),
    avg("cpu_avg_percent").alias("average_cpu"),
    count("resource_id").alias("resource_count")
).show()

# Save processed results
output_dir = BASE_DIR / "data" / "spark_output_new"

idle_df.write.mode("overwrite").option(
    "header", True
).csv(str(output_dir))

print("\nPySpark analysis completed successfully!")

spark.stop()