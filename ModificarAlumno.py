# ModificarAlumno.py
import boto3
import json

def lambda_handler(event, context):
    print(event)
    body = event['body']
    tenant_id = body['tenant_id']
    alumno_id = body['alumno_id']

    # Tomamos todo lo que no sea clave como campos a actualizar
    updates = {k: v for k, v in body.items() if k not in ('tenant_id', 'alumno_id')}
    if not updates:
        return { 'statusCode': 400, 'message': 'No se recibieron campos a actualizar' }

    expr_names = {}
    expr_values = {}
    sets = []
    i = 0
    for k, v in updates.items():
        i += 1
        nk = f"#f{i}"
        nv = f":v{i}"
        expr_names[nk] = k
        expr_values[nv] = v
        sets.append(f"{nk} = {nv}")
    update_expr = "SET " + ", ".join(sets)

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('t_alumnos')
    resp = table.update_item(
        Key={'tenant_id': tenant_id, 'alumno_id': alumno_id},
        UpdateExpression=update_expr,
        ExpressionAttributeNames=expr_names,
        ExpressionAttributeValues=expr_values,
        ConditionExpression="attribute_exists(tenant_id) AND attribute_exists(alumno_id)",
        ReturnValues="ALL_NEW"
    )

    return {
        'statusCode': 200,
        'message': 'Alumno actualizado',
        'alumno': resp.get('Attributes', {})
    }
