import csv
import json
import os

INPUT_FILE = "data-ml/input/cloud_resources.csv"
OUTPUT_FILE = "data-ml/output/processed_resources.json"

os.makedirs("data-ml/output", exist_ok=True)

processed_data = []

# EXTRACT
with open(INPUT_FILE, "r") as file:
    resources = csv.DictReader(file)

    # TRANSFORM
    for resource in resources:
        cpu = float(resource["cpu_usage"])
        memory = float(resource["memory_usage"])

        if cpu >= 85 or memory >= 85:
            health = "CRITICAL"
        elif cpu >= 70 or memory >= 70:
            health = "WARNING"
        else:
            health = "HEALTHY"

        resource["cpu_usage"] = cpu
        resource["memory_usage"] = memory
        resource["cost"] = float(resource["cost"])
        resource["health"] = health

        processed_data.append(resource)

# LOAD
with open(OUTPUT_FILE, "w") as file:
    json.dump(processed_data, file, indent=4)

print("ETL Pipeline Completed Successfully")
print("Total resources processed:", len(processed_data))

for resource in processed_data:
    print(resource["resource_id"], "->", resource["health"])
