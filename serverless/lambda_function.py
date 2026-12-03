import json

def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "CloudOps serverless function executed successfully!",
            "service": "AWS Lambda",
            "region": "ap-south-1"
        })
    }
