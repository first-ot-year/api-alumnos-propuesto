# BuscarAlumno.py
import boto3
import json

def lambda_handler(event, context):
    print(event)
    body = event['body']
    tenant_id = body['tenant_id']
    alumno_id = body['alumno_id']

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('t_alumnos')
    resp = table.get_item(
        Key={'tenant_id': tenant_id, 'alumno_id': alumno_id}
    )

    if 'Item' not in resp:
        return {
            'statusCode': 404,
            'message': 'Alumno no encontrado',
            'tenant_id': tenant_id,
            'alumno_id': alumno_id
        }

    return {
        'statusCode': 200,
        'alumno': resp['Item']
    }
