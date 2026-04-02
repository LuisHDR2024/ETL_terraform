import json
import boto3
from datetime import datetime
from zoneinfo import ZoneInfo   # ← Agregado
import os

sf = boto3.client('stepfunctions', region_name='us-east-1')

def lambda_handler(event, context):

    # Extraer datos del evento S3
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']            # ruta completa dentro del bucket

    # Construir JSON para Step Functions
    step_input = {
        "bucket": bucket,
        "key": key,
    }

    # Ejecutar Step Function
    response = sf.start_execution(
        
        stateMachineArn = os.environ["STATE_MACHINE_ARN"],
        input=json.dumps(step_input)
    )

    print("Ejecución iniciada:", response)

    # Retornar solo datos serializables
    return {
        "status": "OK",
        "executionArn": response.get("executionArn")
    }
    