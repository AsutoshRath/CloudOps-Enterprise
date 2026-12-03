import json
import urllib.parse
from datetime import datetime, timezone

def lambda_handler(event, context):
    print("CloudOps S3 Event Processor started")

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key = urllib.parse.unquote_plus(
            record["s3"]["object"]["key"]
        )

        result = {
            "event": "S3_OBJECT_CREATED",
            "bucket": bucket,
            "object_key": key,
            "processed_at": datetime.now(timezone.utc).isoformat(),
            "status": "SUCCESS"
        }

        print(json.dumps(result))

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "S3 event processed successfully",
            "records_processed": len(event.get("Records", []))
        })
    }
