import json
import math
import os

INPUT = "data-ml/output/processed_resources.json"
OUTPUT = "data-ml/output/ml_predictions.json"

# Labelled training examples: CPU, memory, health
training_data = {
    "HEALTHY": [(20, 25), (35, 40), (45, 50), (55, 55)],
    "WARNING": [(65, 65), (70, 75), (75, 80), (80, 70)],
    "CRITICAL": [(85, 85), (90, 90), (95, 92), (98, 99)]
}

# Train class centroids
centroids = {}

for label, samples in training_data.items():
    centroids[label] = (
        sum(x for x, y in samples) / len(samples),
        sum(y for x, y in samples) / len(samples)
    )

with open(INPUT) as file:
    resources = json.load(file)

predictions = []

# Inference
for resource in resources:
    cpu = resource["cpu_usage"]
    memory = resource["memory_usage"]

    distances = {
        label: math.dist((cpu, memory), center)
        for label, center in centroids.items()
    }

    prediction = min(distances, key=distances.get)

    predictions.append({
        "resource_id": resource["resource_id"],
        "predicted_health": prediction,
        "actual_health": resource["health"],
        "prediction_match": prediction == resource["health"]
    })

os.makedirs("data-ml/output", exist_ok=True)

with open(OUTPUT, "w") as file:
    json.dump(predictions, file, indent=4)

print("ML model training completed")
print("Infrastructure inference completed")

for item in predictions:
    print(item["resource_id"], "->", item["predicted_health"],
          "| Match:", item["prediction_match"])
