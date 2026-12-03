import json
import subprocess

INPUT_FILE = "data-ml/output/processed_resources.json"

with open(INPUT_FILE) as file:
    resources = json.load(file)

sql = """
INSERT INTO infrastructure_analytics
(resource_id, resource_type, cpu_usage, memory_usage, health, cost)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (resource_id) DO UPDATE SET
resource_type = EXCLUDED.resource_type,
cpu_usage = EXCLUDED.cpu_usage,
memory_usage = EXCLUDED.memory_usage,
health = EXCLUDED.health,
cost = EXCLUDED.cost,
processed_at = CURRENT_TIMESTAMP;
"""

for r in resources:
    values = (
        r["resource_id"],
        r["resource_type"],
        r["cpu_usage"],
        r["memory_usage"],
        r["health"],
        r["cost"]
    )

    subprocess.run(
        [
            "docker", "exec", "-i", "cloudops-postgres",
            "psql", "-U", "cloudops_user", "-d", "cloudops",
            "-v", "ON_ERROR_STOP=1",
            "-c", sql.replace("%s", "'{}'").format(*values)
        ],
        check=True
    )

print("Warehouse loading completed:", len(resources), "records")
