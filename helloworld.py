def lambda_handler(event, context):
    print("Triggered by S3!", event)
    return {"status_code": 200}