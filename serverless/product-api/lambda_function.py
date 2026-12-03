import json

PRODUCTS = [
    {
        "id": 1,
        "name": "Cloud VM",
        "description": "Virtual machine infrastructure",
        "price": "1200",
        "created_at": "2026-12-03",
        "updated_at": "2026-12-03"
    },
    {
        "id": 2,
        "name": "Cloud Storage",
        "description": "Scalable object storage",
        "price": "500",
        "created_at": "2026-12-03",
        "updated_at": "2026-12-03"
    },
    {
        "id": 3,
        "name": "Cloud Database",
        "description": "Managed database service",
        "price": "900",
        "created_at": "2026-12-03",
        "updated_at": "2026-12-03"
    }
]

def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(PRODUCTS)
    }
