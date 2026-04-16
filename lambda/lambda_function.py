import json
import base64
import gzip
import boto3

sns = boto3.client('sns')
TOPIC_ARN = "arn:aws:sns:ap-south-1:957325809540:log-alerts"

def lambda_handler(event, context):
    data = base64.b64decode(event['awslogs']['data'])
    decompressed = gzip.decompress(data)
    logs = json.loads(decompressed)

    for log_event in logs['logEvents']:
        message = log_event['message']

        print(message)

        if "ERROR" in message:
            sns.publish(
                TopicArn=TOPIC_ARN,
                Message=f"ALERT: {message}",
                Subject="Critical Alert"
            )

    return {"status": "done"}
