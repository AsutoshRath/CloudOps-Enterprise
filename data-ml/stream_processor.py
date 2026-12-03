import json
import os
from datetime import datetime, timezone

INPUT_FILE = "data-ml/stream/events.jsonl"
OUTPUT_FILE = "data-ml/stream/processed_events.jsonl"

os.makedirs("data-ml/stream", exist_ok=True)

events = [
    {"event_id": 1, "resource": "EC2-001", "cpu": 75},
    {"event_id": 2, "resource": "EC2-002", "cpu": 35},
    {"event_id": 3, "resource": "DB-001", "cpu": 95},
    {"event_id": 4, "resource": "EC2-003", "cpu": 88},
]

# PRODUCE EVENTS
with open(INPUT_FILE, "w") as file:
    for event in events:
        file.write(json.dumps(event) + "\n")

# CONSUME AND PROCESS EVENTS
processed = []

with open(INPUT_FILE, "r") as file:
    for line in file:
        event = json.loads(line)
        cpu = event["cpu"]

        event["severity"] = (
            "CRITICAL" if cpu >= 85
            else "WARNING" if cpu >= 70
            else "NORMAL"
        )

        event["processed_at"] = datetime.now(timezone.utc).isoformat()
        processed.append(event)

with open(OUTPUT_FILE, "w") as file:
    for event in processed:
        file.write(json.dumps(event) + "\n")

print("Stream Processing Completed")
print("Events received:", len(events))
print("Events processed:", len(processed))

for event in processed:
    print(event["resource"], "->", event["severity"])
