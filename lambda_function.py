import json
import boto3

dm = boto3.resource("dynamodb", region_name="eu-north-1")
table = dm.Table("cloud-resume-visitor-count")

def handler(event, context):
    res = table.update_item(Key={"id": "1"}, UpdateExpression="SET #v = if_not_exists(#v, :start) + :inc", ExpressionAttributeNames={"#v": "views"}, ExpressionAttributeValues={":inc": 1, ":start": 0}, ReturnValues="UPDATED_NEW")
    v = int(res["Attributes"]["views"])
    return {"statusCode": 200, "headers": {"Access-Control-Allow-Origin": "*"}, "body": json.dumps({"views": v})}
